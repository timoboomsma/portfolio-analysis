# %% [markdown]
# Ik heb een beetje gekeken naar de theorie over verwachtingswaarden, variantie en standaarddeviatie. Ook heb ik wat verdelingen bekeken zoals in de roadmap staat aangegeven. Hieronder staat een door chat gegenereerd stukje code.

# %%
import numpy as np
import matplotlib.pyplot as plt

samples = np.random.rand(100000)

means = np.cumsum(samples) / np.arange(1,100001)

plt.plot(means)
plt.axhline(0.5,color='red')
plt.show()

# %% [markdown]
# Ik ga nu zelf wat proberen te knutselen. Ik ga uniform verdeelde samples pakken en de mean en variance berekenen:

# %%
samples = np.random.rand(100000)
mean = np.mean(samples)
std = np.std(samples)
print(mean, std)


# %% [markdown]
# Ik heb de theoretische std en mean berekend en die komen exact overeen met de waardes in de code hierboven. Nu een normale verdeling:

# %%
samples = np.random.randn(10000)
mean, std = np.mean(samples), np.std(samples)
print(mean, std)


# %% [markdown]
# Ik heb hetzelfde voor de normaalverdeling gedaan. 

# %%
samples = np.random.randn(10000)
plt.hist(samples, bins=15)
plt.hist(samples, bins=50)
plt.show()


# %% [markdown]
# Nu ga ik de centrale limietstelling visualiseren.

# %%
def unif(n):
    lijst = [np.random.rand(1000) for i in range(n)]
    som = [0 for i in range(1000)]
    mean = [0.5 for i in range(1000)]
    for item in range(n):
        som += (lijst[item] - mean)
    return som
samples = unif(100)
plt.hist(samples, bins=25)
plt.show()
mean, std = np.mean(samples), np.std(samples)
print('mean =', mean, 'std =', std)

# %% [markdown]
# Reflectie:
# Een histogram met weinig bins zegt niet veel over de accuratie van de samples. Empirische verdelingen zijn inperfect, bevatten vaak uitschieters en komen meestal net niet precies overeen met de theorie. De theoretische verdelingen zijn daarentegen wel perfect. Deze geven ook consistente resultaten. Sampling noise kan gezien worden als een resultaat van kans. Als je nog niet erg veel samples hebt maar toevallig was er een uitkomst die eigenlijk zeer onwaarschijnlijk is dan lijkt de verdeling niet te kloppen, dit is een vorm sampling noise.
# De law of large numbers kun je interpreteren als: Als je een kansexperiment vaak genoeg uitvoert convergeren berekende resultaten uit je samples naar de theoretische resultaten, bijvoorbeeld de mean en de std.


