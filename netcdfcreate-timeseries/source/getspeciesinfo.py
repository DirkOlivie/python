def getspeciesinfo(species):
#-----------------
    '''



    '''
#
    if ( species == 'ICEFRAC_as_fraction' ) : finalspecies='siconc' ; standardname='sea_ice_area_fraction'
    else :
        print('+++ getspeciesinfo +++')
        print('No species recognized : ', species)
        quit()
#
    data = { 'origspecies'  : species, \
             'finalspecies' : finalspecies, \
             'standardname' : standardname}
#
    return data
