import seaborn as sns
import matplotlib.pyplot as plt 

# part: 1 what is seaborn - Import and load data

df = sns.load_dataset('penguins')
df.dropna()
print("FIrst 5 rows")
print(df.head())
print()
print(df.info())
print()
print(df.describe())
print()
print("Species:", df['species'].unique())
print("islands:", df['island'].unique())

# part: 2 Histogram

sns.histplot(data=df, x='body_mass_g', bins=20, color='steelblue')
plt.title('distribution of penguin body mass')
plt.xlabel('body mass(grams)')
plt.ylabel('count')
plt.show()

# part: 3 KDE plot and fitting distribution

sns.kdeplot(data=df, x='flipper_length_mm', hue='species', fill=True)
plt.title('Flipper length shape by species (kde)')
plt.xlabel('flipper length (mm)')
plt.show()


sns.histplot(data=df, x='flipper_length_mm', kde=True, color='coral')
plt.title('flipper length - histogram with Kde curve')
plt.xlabel('flipper lenght (mm)')
plt.ylabel('count')
plt.show()

# part: 4 Scatter plot

sns.scatterplot(data=df, x='flipper_length_mm', y='body_mass_g',
hue='species')
plt.title('Flipper length vs body mass by species')
plt.xlabel('flipper length (mm)')
plt.ylabel('body mass (grams)')
plt.show()

# part: 5 heatmap

corr = df.corr(numeric_only =True)
print("Correlation tabel:")
print(corr)
print()

sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlation heatmap - penguin measurments')
plt.show()