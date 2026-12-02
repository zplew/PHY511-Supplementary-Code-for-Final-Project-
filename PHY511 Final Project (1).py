#!/usr/bin/env python
# coding: utf-8

# In[1]:


import numpy as np
import matplotlib.pyplot as plt

alpha_0 = 1 / 137
mu_0 = 0.511e-3
Lambda_L = mu_0 * np.exp(3 * np.pi / (2 * alpha_0))
x = np.linspace(0, 0.999, 10000)
alpha_ratio = 1 / (1 - x)
mu_ratio = np.logspace(0, 6, 1000)
log_mu_ratio = np.log10(mu_ratio)
alpha_mu = alpha_0 / (1 - (2 * alpha_0 / (3 * np.pi)) * np.log(mu_ratio))
inverse_alpha_mu = 1 / alpha_mu
reference_ratios = np.array([1, 10, 100, 1000, 10000, 1000000])
reference_alpha = alpha_0 / (1 - (2 * alpha_0 / (3 * np.pi)) * np.log(reference_ratios))
reference_inverse = 1 / reference_alpha


# In[2]:


plt.figure(figsize=(10, 6))
plt.plot(
    log_mu_ratio,
    alpha_mu,
    color="blue",
    linewidth=2.5,
    label=r"One-Loop Running Coupling $\alpha(\mu)$"
)
plt.axhline(
    y=alpha_0,
    color="red",
    linestyle="--",
    linewidth=1.8,
    label=r"Reference Coupling $\alpha(\mu_0)=1/137$"
)
plt.scatter(
    np.log10(reference_ratios),
    reference_alpha,
    color="darkblue",
    s=45,
    zorder=5
)
plt.title(
    "Figure 2: One-Loop Evolution of the Fine-Structure Constant",
    fontsize=15
)
plt.xlabel(r"$\ln(\mu/\mu_0)$", fontsize=13)
plt.ylabel(r"Fine-Structure Constant $\alpha(\mu)$", fontsize=13)
plt.xlim(0, 6)
plt.ylim(0.00728, 0.00748)
plt.xticks(np.arange(0, 7, 1))
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend(fontsize=10)
plt.tight_layout()
plt.show()


# In[3]:


plt.figure(figsize=(10, 6))
plt.plot(
    log_mu_ratio,
    inverse_alpha_mu,
    color="darkgreen",
    linewidth=2.5,
    label=r"Inverse Running Coupling $1/\alpha(\mu)$"
)
plt.axhline(
    y=1 / alpha_0,
    color="red",
    linestyle="--",
    linewidth=1.8,
    label=r"Reference Value $1/\alpha(\mu_0)=137$"
)
plt.scatter(
    np.log10(reference_ratios),
    reference_inverse,
    color="green",
    s=45,
    zorder=5
)
plt.title(
    "Figure 3: Inverse Fine-Structure Constant vs. Renormalization Scale",
    fontsize=15
)
plt.xlabel(r"$\ln(\mu/\mu_0)$", fontsize=13)
plt.ylabel(r"Inverse Fine-Structure Constant $1/\alpha(\mu)$", fontsize=13)
plt.xlim(0, 6)
plt.ylim(134, 138)
plt.xticks(np.arange(0, 7, 1))
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend(fontsize=10)
plt.tight_layout()
plt.show()


# In[6]:


fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(
    x,
    alpha_ratio,
    color="teal",
    linewidth=2.5,
    label=r"One-Loop QED Running Coupling"
)
ax.axvline(
    x=1,
    color="red",
    linestyle="--",
    linewidth=2,
    label=r"Pole ($\mu=\Lambda_L$)"
)
ax.axvspan(
    0.95,
    1,
    color="orange",
    alpha=0.15,
    label="Strong-Coupling Region"
)
ax.set_xlabel(
    r"$\ln(\mu/\mu_0)/\ln(\Lambda_L/\mu_0)$",
    fontsize=14
)
ax.set_ylabel(
    r"$\alpha(\mu)/\alpha(\mu_0)$",
    fontsize=14
)
plt.title(
    "Figure 4: Evolution of the One-Loop Normalized Electromagnetic Coupling",
    fontsize=16,)
ax.set_xlim(0, 1.05)
ax.set_ylim(0, 25)
ax.set_xticks(np.arange(0, 1.01, 0.1))
ax.set_yticks(np.arange(0, 26, 5))
ax.grid(True, linestyle="--", alpha=0.4)
ax.legend(loc="upper left", fontsize=11)
ax.tick_params(axis="both", labelsize=12)
plt.tight_layout()
plt.show()


# In[ ]:




