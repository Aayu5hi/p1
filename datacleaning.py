import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#import sklearn

df=pd.read_csv("artists.csv")


#df.info()
#print(df.shape)
#print(df.columns)
df = df.dropna(axis=1, how='all')
print("\nnew cols:\n",df.columns)
print(df.shape)
print("\n", df.info(), df.head(),df.tail())

def convert_value(x):
    if pd.isna(x):
        return np.nan

    x = str(x).strip().lower()

    if x.endswith('m'):
        x = x[:-1].replace(',', '.')
        return float(x) * 1_000_000

    elif x.endswith('k'):
        x = x[:-1].replace(',', '.')
        return float(x) * 1_000

    else:
        x = x.replace(',', '.')
        return float(x)



df['IG Followers'] = df['IG Followers'].apply(convert_value)

#print(df['IG Followers'].dtype)
#print(df['IG Followers'].head(10))
#print(df['IG Followers'].tail(10))



bins = [ 0, 1000, 10000, 50000, 100000, 500000, 1000000, float('inf') ]
labels = ['0-1K', '1K-10K', '10K-50K', '50K-100K', '100K-500K', '500K-1M', '1M+' ]

df['Follower Range'] = pd.cut(
    df['IG Followers'],
    bins=bins,
    labels=labels,
    include_lowest=True
)


follower_counts = df['Follower Range'].value_counts().sort_index()

plt.bar(follower_counts.index, follower_counts.values)

plt.xlabel('Follower Range')
plt.ylabel('Number of Artists')
plt.title('Distribution of Artists by Instagram Follower Range')

plt.show()


online_presence = df[
    df['Email/Phone'].notna() &
    (
        df['Using Linktree or similar platforms'].notna() |
        df['Has E-commerce'].notna() 
    )
]

counts = online_presence['Follower Range'].value_counts().sort_index()

plt.bar(counts.index, counts.values)

plt.xlabel('Follower Range')
plt.ylabel('Number of Artists')
plt.title('Follower Distribution of Artists with Linktree/E-commerce and Email/Phone')

plt.show()

contactable = df[df['Email/Phone'].notna()]

counts = contactable['Follower Range'].value_counts().sort_index()

plt.bar(counts.index, counts.values)

plt.xlabel('Follower Range')
plt.ylabel('Number of Artists')
plt.title('Follower Distribution of Artists with Email or Phone')

plt.show()

'''

plt.hist(df['IG Followers'].dropna(), bins=30)

plt.xscale('log')
plt.xlabel('Instagram Followers (log scale)')
plt.ylabel('Number of Artists')
plt.title('Distribution of Instagram Followers')

plt.show()


plt.hist(df['IG Followers'].dropna(), bins=30)
plt.scatter(df['IG Followers', df['Nu']])
plt.xlabel('Instagram Followers')
plt.ylabel('Number of Artists')
plt.title('Distribution of Instagram Followers')

plt.show()

linktree_or_ecommerce = df[
    df['Using Linktree or similar platforms'].notna() |
    df['Has E-commerce'].notna()
]
plt.hist(linktree_or_ecommerce['IG Followers'].dropna(), bins=30)

plt.xscale('log')
plt.xlabel('Instagram Followers (log scale)')
plt.ylabel('Number of Artists')
plt.title('IG Followers — Linktree or E-commerce')

plt.show()

contactable = df[df['Email/Phone'].notna()]
plt.hist(contactable['IG Followers'].dropna(), bins=30)

plt.xscale('log')
plt.xlabel('Instagram Followers (log scale)')
plt.ylabel('Number of Artists')
plt.title('IG Followers — Artists with Email/Phone')

plt.show()


bins = [0, 1000, 10000, 100000, 1000000, float('inf')]
labels = ['0-1K', '1K-10K', '10K-100K', '100K-1M', '1M+']

df['Follower Range'] = pd.cut(
    df['IG Followers'],
    bins=bins,
    labels=labels
)



data = df[['Artist Name', 'IG Followers']].dropna()

plt.scatter(data['IG Followers'], range(len(data)))

plt.xlabel('Instagram Followers')
plt.ylabel('Artist')
plt.title('Instagram Followers of Artists')

plt.xscale('log')
plt.show()

what tf is happening in this code snippet
and instead of scatterplot, how do i make a bar graph 

bins = [0, 1000, 10000, 100000, 1000000, float('inf')]
labels = ['0-1K', '1K-10K', '10K-100K', '100K-1M', '1M+']

df['Follower Range'] = pd.cut(
    df['IG Followers'],
    bins=bins,
    labels=labels
)



data = df[['Artist Name', 'IG Followers']].dropna()

plt.scatter(data['IG Followers'], range(len(data)))

plt.xlabel('Instagram Followers')
plt.ylabel('Artist')
plt.title('Instagram Followers of Artists')

plt.xscale('log')
plt.show()

what tf is happening in this code snippet
and instead of scatterplot, how do i make a bar graph 
'''