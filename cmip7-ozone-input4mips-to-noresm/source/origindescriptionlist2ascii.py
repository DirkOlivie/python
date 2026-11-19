def origindescriptionlist2ascii(origindescriptionlist) :
#------------------------------
    '''



    '''
    origin=''

    for origindescription in origindescriptionlist :
#       year
        origin=origin+'year:'+str("%4.4i"% origindescription['year'])+','
#       origyear
        origin=origin+'contributing year:'+str("%4.4i"% origindescription['origyear']) \
                                          +             origindescription['fromclim']+','
#       i4mpdownload
        origin=origin+'sourceid:'+origindescription['i4mpdownload']+','
#       scenario
        origin=origin+'scenario:'+origindescription['scenario']+','
#
#       go to new line
        origin=origin+'\n'

    return origin
