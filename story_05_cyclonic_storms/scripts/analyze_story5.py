#!/usr/bin/env python3
from pathlib import Path
import hashlib, json, datetime, warnings
import numpy as np, pandas as pd, requests
from scipy.stats import pearsonr, spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
RAW=ROOT/'data/raw'; OUT=ROOT/'data/processed'; FIG=ROOT/'figures'
YEARS=pd.Index(range(1995,2025),name='year')
URLS={
 'nasa_global_temperature.csv':'https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv',
 'ibtracs_since1980.csv':'https://www.ncei.noaa.gov/pub/data/ibtracs/v04r01/access/csv/ibtracs.since1980.list.v04r01.csv',
 'spc_actual_tornadoes.csv':'https://www.spc.noaa.gov/wcm/data/1950-2024_actual_tornadoes.csv',
}
SPC_ALT='https://huggingface.co/datasets/aerostratospheric/spc-tornado-history/resolve/main/1950-2024_actual_tornadoes.csv'

def fetch(filename,url,alternates=()):
    RAW.mkdir(parents=True,exist_ok=True)
    target=RAW/filename
    if target.is_file() and target.stat().st_size>200:
        return target
    for link in (url,*alternates):
        try:
            print('Retrieving',link,flush=True)
            with requests.get(link,timeout=(25,160),stream=True,headers={'User-Agent':'DATA608-Student-Research/1.0'}) as resp:
                resp.raise_for_status()
                with target.open('wb') as f:
                    for chunk in resp.iter_content(1024*1024):
                        if chunk: f.write(chunk)
            if target.stat().st_size>200: return target
        except Exception as exc:
            target.unlink(missing_ok=True)
            print('  Unable:',str(exc)[:140])
    raise RuntimeError(f'Could not fetch {filename}. Download an official CSV manually into {RAW} and rerun. Source: {url}')

def nasa():
    path=fetch('nasa_global_temperature.csv',URLS['nasa_global_temperature.csv'])
    with path.open(encoding='utf-8-sig',errors='replace') as f:
        header=next((i for i,line in enumerate(f) if line.strip().startswith('Year,')),None)
    if header is None: raise ValueError('NASA source format: Year header missing')
    d=pd.read_csv(path,skiprows=header,dtype=str,skipinitialspace=True)
    d.columns=d.columns.str.strip()
    if not {'Year','J-D'}.issubset(d): raise ValueError('NASA fields Year or J-D missing')
    d['year']=pd.to_numeric(d['Year'],errors='coerce')
    d['temp_anomaly_c']=pd.to_numeric(d['J-D'],errors='coerce')
    d=d[d.year.isin(YEARS)].dropna(subset=['temp_anomaly_c'])
    # NASA GISTEMP V4 current file reports degrees C directly (e.g. 2024 1.28).
    # Some legacy presentations encode hundredths of degrees: detect rather than blindly divide.
    magnitude=d.temp_anomaly_c.abs().median()
    if magnitude>5: d['temp_anomaly_c']/=100
    if len(d)!=30 or d.year.duplicated().any(): raise ValueError('NASA data not 30 unique years 1995–2024')
    if (d.temp_anomaly_c.abs()>3).any(): raise ValueError('NASA anomaly unit or data error: values >3 °C')
    return d.set_index('year')[['temp_anomaly_c']].rename_axis('year')

def cyclones():
    p=fetch('ibtracs_since1980.csv',URLS['ibtracs_since1980.csv'])
    cols=['SID','SEASON','BASIN','USA_WIND']
    d = pd.read_csv(
    p,
    skiprows=[1],
    usecols=cols,
    low_memory=False,
    keep_default_na=False,
    na_values=["", " "]
)
    for c in ('SEASON','USA_WIND'):d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[d.SEASON.isin(YEARS)&d.BASIN.isin(['NA','WP'])]
    storms=d.groupby(['SEASON','BASIN','SID'],as_index=False)['USA_WIND'].max()
    out=pd.DataFrame(index=YEARS)
    for basin,prefix in [('NA','atlantic'),('WP','west_pacific')]:
        subset=storms[storms.BASIN.eq(basin)]
        # >=64kt means hurricane strength in Atlantic and typhoon strength in West Pacific.
        # USA_WIND is agency harmonized one-minute maximum sustained wind, not central pressure.
        withwind=subset.dropna(subset=['USA_WIND'])
        strong=withwind[withwind.USA_WIND>=64]
        out[prefix+'_strong_count']=strong.groupby('SEASON').size().reindex(YEARS,fill_value=0)
        out[prefix+'_mean_peak_wind_kt']=strong.groupby('SEASON').USA_WIND.mean().reindex(YEARS)
        out[prefix+'_count_ge34kt']=withwind[withwind.USA_WIND>=34].groupby('SEASON').size().reindex(YEARS,fill_value=0)
        out[prefix+'_wind_coverage']=withwind.groupby('SEASON').size().reindex(YEARS,fill_value=0)
        out[prefix+'_total_observed_ids']=subset.groupby('SEASON').size().reindex(YEARS,fill_value=0)
        if (out[prefix+'_wind_coverage']==0).any():
            raise ValueError(f'No USA_WIND observations for a {prefix} year: zero cannot be treated as no storms')
    return out

def tornadoes():
    p=fetch('spc_actual_tornadoes.csv',URLS['spc_actual_tornadoes.csv'],(SPC_ALT,))
    d=pd.read_csv(p,low_memory=False)
    needed={'yr','mag'}
    if not needed.issubset(d.columns):raise ValueError(f'SPC CSV missing fields {needed-set(d.columns)}')
    for col in ('yr','mag'):d[col]=pd.to_numeric(d[col],errors='coerce')
    d=d[d.yr.isin(YEARS)].copy()
    # The actual_tornadoes file can include path segments; de-duplicate by NOAA tornado identifier
    # where present. Unlike row counts this avoids cross-state double counting.
    if 'om' in d.columns:
        d['om']=pd.to_numeric(d.om,errors='coerce')
        d=d.sort_values(['yr','om']).drop_duplicates(['yr','om'],keep='first')
    elif 'sg' in d.columns:
        d=d[pd.to_numeric(d.sg,errors='coerce').isin([0,1])]
    out=pd.DataFrame(index=YEARS)
    out['us_tornado_count']=d.groupby('yr').size().reindex(YEARS,fill_value=0)
    valid=d[d.mag.between(0,5)]
    out['us_tornado_strong_count']=valid[valid.mag>=2].groupby('yr').size().reindex(YEARS,fill_value=0)
    out['us_tornado_rated_count']=valid.groupby('yr').size().reindex(YEARS,fill_value=0)
    out['us_tornado_strong_share']=out.us_tornado_strong_count/out.us_tornado_rated_count.replace(0,np.nan)
    if (out.us_tornado_count==0).any():raise ValueError('Missing SPC year (0 events): inspect input before continuing')
    return out

def stats(df):
    metrics=['atlantic_strong_count','atlantic_mean_peak_wind_kt','west_pacific_strong_count',
             'west_pacific_mean_peak_wind_kt','us_tornado_count','us_tornado_strong_count','us_tornado_strong_share']
    records=[]
    for metric in metrics:
        s=df[['temp_anomaly_c',metric]].dropna()
        if len(s)<25:raise ValueError(f'Too few matched observations: {metric} {len(s)}')
        x=s.temp_anomaly_c.to_numpy(); y=s[metric].to_numpy()
        pear=pearsonr(x,y); spear=spearmanr(x,y)
        changes=s.diff().dropna()
        dr=pearsonr(changes.temp_anomaly_c,changes[metric]).statistic if len(changes)>2 and changes[metric].std()>0 else float('nan')
        records.append({'metric':metric,'n_years':len(s),'pearson_r':round(float(pear.statistic),4),
                        'pearson_p':round(float(pear.pvalue),5),'spearman_r':round(float(spear.statistic),4),
                        'spearman_p':round(float(spear.pvalue),5),'first_difference_pearson_r':round(float(dr),4)})
    return pd.DataFrame(records)

def charts(df,corr):
    FIG.mkdir(parents=True,exist_ok=True)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})
    NAVY='#18354f'; BLUE='#227ca2'; ORANGE='#d46b3d'; GRAY='#6c7d87'; years=df.index
    def finish(name):
        plt.tight_layout(pad=2);plt.savefig(FIG/name,dpi=200,bbox_inches='tight',facecolor='white');plt.close()
    fig,ax=plt.subplots(figsize=(10,4.2));ax.plot(years,df.temp_anomaly_c,lw=2.8,color=ORANGE);ax.axhline(0,color=GRAY,lw=1)
    ax.set(title='Global temperature anomaly rose over 1995–2024',xlabel='Year',ylabel='°C relative to 1951–1980');ax.grid(axis='y',alpha=.18);finish('01_temperature.png')
    for file, cols,title,unit in [
        ('02_storm_frequency.png',['atlantic_strong_count','west_pacific_strong_count'],'Hurricane- and typhoon-strength storms: annual counts','Storms per season'),
        ('03_storm_intensity.png',['atlantic_mean_peak_wind_kt','west_pacific_mean_peak_wind_kt'],'Mean of storms’ peak sustained winds by season','Knots (1-minute, harmonized)'),
        ('04_tornadoes.png',['us_tornado_count','us_tornado_strong_count'],'U.S. tornado reports and F/EF2+ tornadoes','Tornadoes per year')]:
        fig,ax=plt.subplots(figsize=(10,4.2))
        for col,color,lab in zip(cols,[BLUE,ORANGE],['Atlantic hurricanes' if 'atlantic' in cols[0] else 'All reported tornadoes','West Pacific typhoons' if 'atlantic' in cols[0] else 'F/EF2+ tornadoes']):
            ax.plot(years,df[col],lw=2,color=color,label=lab)
        ax.set(title=title,xlabel='Year',ylabel=unit);ax.grid(axis='y',alpha=.18);ax.legend(frameon=False,ncol=2,loc='upper center');finish(file)
    metrics=[('atlantic_strong_count','Atlantic hurricanes'),('west_pacific_strong_count','West Pacific typhoons'),('us_tornado_strong_count','U.S. strong tornadoes')]
    fig,axes=plt.subplots(1,3,figsize=(13,4.4))
    for ax,(metric,label) in zip(axes,metrics):
        s=df[['temp_anomaly_c',metric]].dropna()
        r=float(pearsonr(s.temp_anomaly_c,s[metric]).statistic)
        ax.scatter(s.temp_anomaly_c,s[metric],s=32,alpha=.75,color=BLUE)
        ax.set(title=label+'\nPearson r = '+f'{r:+.2f}',xlabel='Global temperature anomaly (°C)',ylabel='Annual count');ax.grid(alpha=.15)
    finish('05_temperature_scatter.png')
    fig,ax=plt.subplots(figsize=(10,4.3)); b=corr.set_index('metric').loc[[a for a,_ in metrics]]
    ax.barh([t for _,t in metrics],b.pearson_r,color=[BLUE,BLUE,ORANGE]);ax.axvline(0,color=NAVY,lw=1)
    ax.set(xlim=(-1,1),xlabel='Pearson correlation (−1 to +1)',title='Annual temperature–storm-count correlations (not causation)');ax.grid(axis='x',alpha=.15);finish('06_correlations_summary.png')

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    panel=nasa().join(cyclones()).join(tornadoes())
    if panel.shape[0]!=30 or panel.isna().all(axis=1).any():raise ValueError('Incomplete year-aligned panel')
    panel.to_csv(OUT/'annual_metrics_1995_2024.csv',float_format='%.5f')
    cor=stats(panel);cor.to_csv(OUT/'correlation_results.csv',index=False)
    charts(panel,cor)
    manifest={name:{'source_url':url,'sha256':hashlib.sha256((RAW/name).read_bytes()).hexdigest(),
                    'bytes':(RAW/name).stat().st_size} for name,url in URLS.items()}
    manifest['generated_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    manifest['years']='1995–2024';manifest['note']='SPC file may use documented secondary mirror; see SOURCES.md'
    (OUT/'provenance.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    print('SUCCESS: verified annual analysis, correlations, 6 figure PNGs saved')
    print(cor.to_string(index=False))
    print('NEXT: python scripts/build_presentation.py (uses validated charts and computed statistics).')

if __name__ == "__main__":
    main()
