def getcmip6expidinfo(expid):
#--------------------
    '''


    '''
#   2x2 historical    
    if   ( expid == 'NHIST_f19_tn14_20190625ext'    ) : model='NorESM2-LM' ; scenario='historical' ; identifier='r1i1p1f1'
    elif ( expid == 'NHIST_02_f19_tn14_20190801ext' ) : model='NorESM2-LM' ; scenario='historical' ; identifier='r2i1p1f1'
    elif ( expid == 'NHIST_03_f19_tn14_20190801ext' ) : model='NorESM2-LM' ; scenario='historical' ; identifier='r3i1p1f1'
#   1x1 historical
    elif ( expid == 'NHISTfrc2_f09_tn14_20191001ext'    ) : model='NorESM2-MM' ; scenario='historical' ; identifier='r1i1p1f1'
    elif ( expid == 'NHISTfrc2_02_f09_tn14_20200427ext' ) : model='NorESM2-MM' ; scenario='historical' ; identifier='r2i1p1f1'
    elif ( expid == 'NHISTfrc2_03_f09_tn14_20200519ext' ) : model='NorESM2-MM' ; scenario='historical' ; identifier='r3i1p1f1'
#   2x2 scenarios
    elif ( expid == 'NSSP126frc2_f19_tn14_20191014'    ) : model='NorESM2-lM' ; scenario='ssp126' ; identifier='r1i1p1f1'
    elif ( expid == 'NSSP245frc2_f19_tn14_20191014'    ) : model='NorESM2-lM' ; scenario='ssp245' ; identifier='r1i1p1f1'
    elif ( expid == 'NSSP245frc2_02_f19_tn14_20191014' ) : model='NorESM2-lM' ; scenario='ssp245' ; identifier='r2i1p1f1'
    elif ( expid == 'NSSP245frc2_03_f19_tn14_20191014' ) : model='NorESM2-lM' ; scenario='ssp245' ; identifier='r3i1p1f1'
    elif ( expid == 'NSSP370frc2_f19_tn14_20191014'    ) : model='NorESM2-lM' ; scenario='ssp370' ; identifier='r1i1p1f1'
    elif ( expid == 'NSSP370frc2_02_f19_tn14_20191118' ) : model='NorESM2-lM' ; scenario='ssp370' ; identifier='r2i1p1f1'
    elif ( expid == 'NSSP370frc2_03_f19_tn14_20191118' ) : model='NorESM2-lM' ; scenario='ssp370' ; identifier='r3i1p1f1'
    elif ( expid == 'NSSP585frc2_f19_tn14_20191014'    ) : model='NorESM2-lM' ; scenario='ssp585' ; identifier='r1i1p1f1'
#   1x1 scenarios
    elif ( expid == 'NSSP126frc2_f09_tn14_20191105' ) : model='NorESM2-MM' ; scenario='ssp126' ; identifier='r1i1p1f1' 
    elif ( expid == 'NSSP245frc2_f09_tn14_20191105' ) : model='NorESM2-MM' ; scenario='ssp245' ; identifier='r1i1p1f1'
    elif ( expid == 'NSSP370frc2_f09_tn14_20191105' ) : model='NorESM2-MM' ; scenario='ssp370' ; identifier='r1i1p1f1'
    elif ( expid == 'NSSP585frc2_f09_tn14_20191105' ) : model='NorESM2-MM' ; scenario='ssp585' ; identifier='r1i1p1f1'
    else : 
        print('+++ getexpidinfo +++')
        print('No expid recognized : ', expid)
        quit()

    data = { 'model' : model, \
             'scenario' : scenario, \
             'identifier' : identifier}

    return data
