plt.hist(df['IG Followers'].dropna(), bins=30)

plt.xscale('log')
plt.xlabel('Instagram Followers (log scale)')
plt.ylabel('Number of Artists')
plt.title('Distribution of Instagram Followers')

plt.show()
#test 1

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
#scatterplot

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
