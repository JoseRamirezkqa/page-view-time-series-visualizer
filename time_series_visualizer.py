import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=["date"], index_col="date")
df = df.drop(df[(df['value'] < df['value'].quantile(0.025))|(df['value'] > df['value'].quantile(0.975))].index)

def draw_line_plot():
    fig, ax= plt.subplots(figsize=(25,10))
    ax.plot(df.index, df['value'], color="red")
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")
    return fig

def draw_bar_plot():
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month
    df_bar = df_bar.groupby(['year', 'month']).mean().reset_index()
    df_bar['month'] = pd.to_datetime(df_bar["month"], format='%m').dt.strftime('%b')
    meses_orden = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    df_bar['month'] = pd.Categorical(df_bar['month'],
                                        categories=meses_orden,
                                        ordered=True)
    fig, ax = plt.subplots(figsize=(15,8))
    ax = sns.barplot(data=df_bar, x="year", y="value", hue="month",
        palette=sns.color_palette("tab10", 12), width=0.4,ax=ax)
    ax.set_xlabel("Years")
    ax.set_ylabel("Avarega Page View")
    ax.set_title("Average Page Views")  
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    df_box = df.copy()
    df_box['year'] = df_box.index.year
    df_box['month'] = df_box.index.month
    df_grouped = df_box.groupby(['year', 'month']).mean().reset_index()
    df_box['month'] = pd.to_datetime(df_box["month"], format='%m').dt.strftime('%b')
    meses_orden = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    df_box['month'] = pd.Categorical(df_box['month'],
                                        categories=meses_orden,
                                        ordered=True)
    fig, ax = plt.subplots(1,2,figsize=(15,8))
    sns.boxplot(x='year', y='value', data=df_box, ax=ax[0], palette=sns.color_palette("tab10", 12))
    ax[0].set_title("Year-wise Box Plot (Trend)")
    ax[0].set_xlabel("Year")
    ax[0].set_ylabel("Page Views")
    sns.boxplot(x='month', y='value', data=df_box, ax=ax[1], palette=sns.color_palette("tab10", 12))
    ax[1].set_title("Month-wise Box Plot (Seasonality)")
    ax[1].set_xlabel("Month")
    ax[1].set_ylabel("Page Views")
    return fig
