#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Arbeidskrav 1 - Sammenligning av årlige kostnader mellom elbil og bensinbil

Av Mina Skjennem  mina_skjennem@hotmail.com

Oppdatert 2025 09 21

"""

#%% Årlig bilforbruk

km_per_aar = 10000 # [antall kilometer jeg kjører i året]

#%% Faste kostnader for bil uavhengig av type

trafikkforsikringsavgift = 8.38*365 # [trafikkforsikringsavgift per år]

#%% Faste kostnader for elbil

forsikring_elbil = 5000 # [forsikringspris elbil per år]
stroemforbruk_elbil = 0.2*km_per_aar # [kWh strømforbruk per år]
stroempris_elbil = 2*stroemforbruk_elbil # [pris for strøm per år]
bom_elbil = 0.1*km_per_aar # [bompris elbil per år]

#%% Faste kostnader for bensinbil

forsikring_bensinbil = 7500 # [forsikringspris bensinbil per år]
bensinpris_bensinbil = 1*km_per_aar # [bensinpris per år]
bom_bensinbil = 0.3*km_per_aar # [bompris per år]

#%%Pris for elbil vs. bensinbil 

totalkostnad_bensinbil = forsikring_bensinbil + trafikkforsikringsavgift + bensinpris_bensinbil + bom_bensinbil
totalkostnad_elbil = forsikring_elbil + trafikkforsikringsavgift + stroempris_elbil + bom_elbil
kostnadsdifferanse = totalkostnad_bensinbil - totalkostnad_elbil

print("Totalkostnad bensinbil =" , totalkostnad_bensinbil, "Totalkostnad elbil =" , totalkostnad_elbil, "Kostnadsdifferanse =" , kostnadsdifferanse)
