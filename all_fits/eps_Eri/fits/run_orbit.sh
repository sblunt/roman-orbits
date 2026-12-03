run_gp=True

radvel fit -s 22049_radvel.py -d "results_gp${run_gp}"
radvel plot -t rv -s 22049_radvel.py -d "results_gp${run_gp}"
radvel mcmc -s 22049_radvel.py -d "results_gp${run_gp}" --nsteps 6500
radvel derive -s 22049_radvel.py -d "results_gp${run_gp}"
radvel plot -t rv trend derived corner -s 22049_radvel.py -d "results_gp${run_gp}"