import numpy as np

V_so = 2.22e14
V_ss = 16.1e14
V_de = 118e14
V_sed = np.array([18e10, 5e10])
D_sed = np.array([0.02, 0.01])
burial = np.array([30e-5,3e-5])*3
kM_burial = burial / D_sed

Kd_sed_hg2 = 1e4
Kd_sed_mehg = 10**2.7
POR = 0.68
Sedsolid = (1-POR)*1.5
C_sed_factor = (V_sed * Sedsolid * 1e-15 * 1e6)**-1
TOR = 1 - np.log(POR**2)
D_sed_water = 6e-10 / (1 + 0.048*24) # m2/s
A_sed = V_sed / D_sed
F_up_sed_shelf = (POR * D_sed_water / TOR) * (1 /  D_sed[0] / 0.01) 
F_up_sed_deep = (POR * D_sed_water / TOR) * (1 /  D_sed[1] / 0.01) 
F_down_sed_shelf = (POR * D_sed_water / TOR) * (1 /  180 / 0.01) 
F_down_sed_deep = (POR * D_sed_water / TOR) * (1 /  2160 / 0.01) 
kM_sed_water_ss = 3600 * 24 * 365 * F_up_sed_shelf
kM_sed_water_de = 3600 * 24 * 365 * F_up_sed_deep
kM_water_sed_ss = 3600 * 24 * 365 * F_down_sed_shelf
kM_water_sed_de = 3600 * 24 * 365 * F_down_sed_deep
D_w = 0.8e-4
z_diff_so = 20
z_diff_ss = 140
z_diff_de = 300
kM_diff_so_ss = D_w / (z_diff_ss - z_diff_so)/20 * 3600 * 24 * 365 # D / dz / thickness
kM_diff_ss_so = D_w / (z_diff_ss - z_diff_so)/180 * 3600 * 24 * 365
kM_diff_ss_de = D_w / (z_diff_de - z_diff_ss)/180 * 3600 * 24 * 365
kM_diff_de_ss = D_w / (z_diff_de - z_diff_ss)/2160 * 3600 * 24 * 365

k_settling_Hg2_so_ss = 37/73
k_settling_Hg2_ss_de = 6/280
k_settling_Hg2_ss_shelf = 30/280
k_settling_Hg2_de_deep = 8/1890
k_settling_MeHg_so_ss = 1.5/3.8
k_settling_MeHg_ss_de = 0.1/35
k_settling_MeHg_ss_shelf = 1.3/35
k_settling_MeHg_de_deep = 0.1/451

k_outflow_so = 10/81
k_outflow_ss = 18/314
k_outflow_de = 9.0/451
k_flow_ss_de = 7/314

rates= {
    #Evasion
    'hg0_evasion': (32/4, 'hg0_surface_ocean', 'out'), # Dastoor et al. 2022
    'dmhg_evasion': (4.5/2.1, 'dmhg_surface_ocean', 'out'), # Jonsson et al. 2022  
    
    #Diffusion.   All Soerensen et al. 2016 parametrization
    'hg0_diffusion_to_subsurface': (kM_diff_so_ss, 'hg0_surface_ocean', 'hg0_subsurface_ocean'),
    'hg2_diffusion_to_subsurface': (kM_diff_so_ss, 'hg2_surface_ocean', 'hg2_subsurface_ocean'),
    'mmhg_diffusion_to_subsurface': (kM_diff_so_ss, 'mmhg_surface_ocean', 'mmhg_subsurface_ocean'),
    'dmhg_diffusion_to_subsurface': (kM_diff_so_ss, 'dmhg_surface_ocean', 'dmhg_subsurface_ocean'), 
    'hg0_diffusion_from_subsurface': (kM_diff_ss_so, 'hg0_subsurface_ocean', 'hg0_surface_ocean'),
    'hg2_diffusion_from_subsurface': (kM_diff_ss_so, 'hg2_subsurface_ocean', 'hg2_surface_ocean'),
    'mmhg_diffusion_from_subsurface': (kM_diff_ss_so, 'mmhg_subsurface_ocean', 'mmhg_surface_ocean'),
    'dmhg_diffusion_from_subsurface': (kM_diff_ss_so, 'dmhg_subsurface_ocean', 'dmhg_surface_ocean'), 
    'hg0_diffusion_to_deep': (kM_diff_ss_de, 'hg0_subsurface_ocean', 'hg0_deep_ocean'),
    'hg2_diffusion_to_deep': (kM_diff_ss_de, 'hg2_subsurface_ocean', 'hg2_deep_ocean'),
    'mmhg_diffusion_to_deep': (kM_diff_ss_de, 'mmhg_subsurface_ocean', 'mmhg_deep_ocean'),
    'dmhg_diffusion_to_deep': (kM_diff_ss_de, 'dmhg_subsurface_ocean', 'dmhg_deep_ocean'),
    'hg0_diffusion_from_deep': (kM_diff_de_ss, 'hg0_deep_ocean', 'hg0_subsurface_ocean'),
    'hg2_diffusion_from_deep': (kM_diff_de_ss, 'hg2_deep_ocean', 'hg2_subsurface_ocean'),
    'mmhg_diffusion_from_deep': (kM_diff_de_ss, 'mmhg_deep_ocean', 'mmhg_subsurface_ocean'),
    'dmhg_diffusion_from_deep': (kM_diff_de_ss, 'dmhg_deep_ocean', 'dmhg_subsurface_ocean'), 
    
    #Settling. Soerensen et al. 2016 unless otherwise noted
    'hg2_settling_to_subsurface': (3*k_settling_Hg2_so_ss, 'hg2_surface_ocean', 'hg2_subsurface_ocean'), # Changed to keep in line with Dastoor 2022 deep ocean budget
    'mmhg_settling_to_subsurface': (3*k_settling_MeHg_so_ss, 'mmhg_surface_ocean', 'mmhg_subsurface_ocean'), # Changed to keep in line with Dastoor 2022 deep ocean budget
    'hg2_settling_to_deep': (1.7*k_settling_Hg2_ss_de, 'hg2_subsurface_ocean', 'hg2_deep_ocean'),# Changed to keep in line with Dastoor 2022 deep ocean budget
    'mmhg_settling_to_deep': (1.7*k_settling_MeHg_ss_de, 'mmhg_subsurface_ocean', 'mmhg_deep_ocean'),# Changed to keep in line with Dastoor 2022 deep ocean budget
    'hg2_settling_to_shelf': (1.7*k_settling_Hg2_ss_shelf, 'hg2_subsurface_ocean', 'hg2_shelf_sediment'),# Changed to keep in line with Dastoor 2022 deep ocean budget
    'mmhg_settling_to_shelf': (1.7*k_settling_MeHg_ss_shelf, 'mmhg_subsurface_ocean', 'mmhg_shelf_sediment'),# Changed to keep in line with Dastoor 2022 deep ocean budget
    'hg2_settling_to_deep_sediment': (k_settling_Hg2_de_deep, 'hg2_deep_ocean', 'hg2_deep_sediment'),
    'mmhg_settling_to_deep_sediment': (k_settling_MeHg_de_deep, 'mmhg_deep_ocean', 'mmhg_deep_sediment'),
    
    #Sediments. Soerensen et al. 2016 unless otherwise noted
    'hg2_burial_shelf': (kM_burial[0], 'hg2_shelf_sediment', 'out'),
    'mmhg_burial_shelf': (kM_burial[0], 'mmhg_shelf_sediment', 'out'),
    'hg2_burial_deep': (kM_burial[1], 'hg2_deep_sediment', 'out'),
    'mmhg_burial_deep': (kM_burial[1], 'mmhg_deep_sediment', 'out'),
    'hg2_diffusion_to_shelf': (kM_water_sed_ss, 'hg2_subsurface_ocean','hg2_shelf_sediment'),
    'mmhg_diffusion_to_shelf': (kM_water_sed_ss, 'mmhg_subsurface_ocean','mmhg_shelf_sediment'),
    'hg2_diffusion_to_deep_sediment': (kM_water_sed_de, 'hg2_deep_ocean','hg2_deep_sediment'),
    'mmhg_diffusion_to_deep_sediment': (kM_water_sed_de, 'mmhg_deep_ocean','mmhg_deep_sediment'),
    'hg2_diffusion_from_shelf': (kM_sed_water_ss / Kd_sed_hg2 / Sedsolid,'hg2_shelf_sediment', 'hg2_subsurface_ocean'),
    'mmhg_diffusion_from_shelf': (3*kM_sed_water_ss / Kd_sed_mehg / Sedsolid,'mmhg_shelf_sediment', 'mmhg_subsurface_ocean'),
    'hg2_diffusion_from_deep_sediment': (kM_sed_water_de / Kd_sed_hg2 / Sedsolid,'hg2_deep_sediment', 'hg2_deep_ocean'),
    'mmhg_diffusion_from_deep_sediment': (kM_sed_water_de / Kd_sed_mehg / Sedsolid,'mmhg_deep_sediment', 'mmhg_deep_ocean'),

    #Flow. Soerensen et al. 2016 unless otherwise noted
    'hg0_flow_to_North_Atlantic_surface': (k_outflow_so, 'hg0_surface_ocean', 'out'),
    'hg2_flow_to_North_Atlantic_surface': (k_outflow_so, 'hg2_surface_ocean', 'out'),
    'mmhg_flow_to_North_Atlantic_surface': (k_outflow_so, 'mmhg_surface_ocean', 'out'),
    'dmhg_flow_to_North_Atlantic_surface': (k_outflow_so, 'dmhg_surface_ocean', 'out'),
    'hg0_flow_to_North_Atlantic_subsurface': (k_outflow_ss*1.3, 'hg0_subsurface_ocean', 'out'), # Changed to keep in line with Dastoor 2022 deep ocean budget
    'hg2_flow_to_North_Atlantic_subsurface': (k_outflow_ss*1.3, 'hg2_subsurface_ocean', 'out'), # Changed to keep in line with Dastoor 2022 deep ocean budget
    'mmhg_flow_to_North_Atlantic_subsurface': (k_outflow_ss*1.3, 'mmhg_subsurface_ocean', 'out'), # Changed to keep in line with Dastoor 2022 deep ocean budget
    'dmhg_flow_to_North_Atlantic_subsurface': (k_outflow_ss*1.3, 'dmhg_subsurface_ocean', 'out'), # Changed to keep in line with Dastoor 2022 deep ocean budget
    'hg0_flow_to_deep': (k_flow_ss_de, 'hg0_subsurface_ocean', 'hg0_deep_ocean'),
    'hg2_flow_to_deep': (k_flow_ss_de, 'hg2_subsurface_ocean', 'hg2_deep_ocean'),
    'mmhg_flow_to_deep': (k_flow_ss_de, 'mmhg_subsurface_ocean', 'mmhg_deep_ocean'),
    'dmhg_flow_to_deep': (k_flow_ss_de, 'dmhg_subsurface_ocean', 'dmhg_deep_ocean'),
    'hg0_flow_to_North_Atlantic_deep': (k_outflow_de*1.3, 'hg0_deep_ocean', 'out'), # Changed to keep in line with Dastoor 2022 deep ocean budget
    'hg2_flow_to_North_Atlantic_deep': (k_outflow_de*1.3, 'hg2_deep_ocean', 'out'), # Changed to keep in line with Dastoor 2022 deep ocean budget
    'mmhg_flow_to_North_Atlantic_deep': (k_outflow_de*1.3, 'mmhg_deep_ocean', 'out'), # Changed to keep in line with Dastoor 2022 deep ocean budget
    'dmhg_flow_to_North_Atlantic_deep': (k_outflow_de*1.3, 'dmhg_deep_ocean', 'out'), # Changed to keep in line with Dastoor 2022 deep ocean budget

    #Chemistry. Low methylation scenario
    'hg0_oxidation_surface': (8300/8.0, 'hg0_surface_ocean', 'hg2_surface_ocean'),
    'hg2_reduction_surface': (8390/73, 'hg2_surface_ocean', 'hg0_surface_ocean'),
    'hg2_methylation_surface': (0.0001*365, 'hg2_surface_ocean', 'mmhg_surface_ocean'),
    'mmhg_demethylation_surface': (0.01*365, 'mmhg_surface_ocean', 'hg2_surface_ocean'),
    'mmhg_methylation_surface': (3.5/3.8, 'mmhg_surface_ocean', 'dmhg_surface_ocean'),
    'dmhg_demethylation_surface': (1.0/2.1, 'dmhg_surface_ocean', 'mmhg_surface_ocean'),
    
    'hg0_oxidation_subsurface': (200/34, 'hg0_subsurface_ocean', 'hg2_subsurface_ocean'),
    'hg2_reduction_subsurface': (203/280, 'hg2_subsurface_ocean', 'hg0_subsurface_ocean'),
    'hg2_methylation_subsurface': (0.25*950/280, 'hg2_subsurface_ocean', 'mmhg_subsurface_ocean'),
    'mmhg_demethylation_subsurface': (930/35, 'mmhg_subsurface_ocean', 'hg2_subsurface_ocean'),
    'mmhg_methylation_subsurface': (25/35, 'mmhg_subsurface_ocean', 'dmhg_subsurface_ocean'),
    'dmhg_demethylation_subsurface': (8/70, 'dmhg_subsurface_ocean', 'mmhg_subsurface_ocean'),
    
    'hg2_methylation_shelf': (0.03*365/ Kd_sed_hg2 / Sedsolid, 'hg2_shelf_sediment', 'mmhg_shelf_sediment'),
    'hg2_methylation_deep': (0.03*365 / Kd_sed_hg2 / Sedsolid, 'hg2_deep_sediment', 'mmhg_deep_sediment'),
    'mehg_demethylation_shelf': (0.58*365/ Kd_sed_mehg / Sedsolid, 'mmhg_shelf_sediment', 'hg2_shelf_sediment'),
    'mehg_demethylation_deep': (0.58*365 / Kd_sed_mehg / Sedsolid, 'mmhg_deep_sediment', 'hg2_deep_sediment'),
    
}