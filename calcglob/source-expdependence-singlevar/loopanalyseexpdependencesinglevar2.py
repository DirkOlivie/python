import analyseexpdependencesinglevar

def loopanalyseexpdependencesinglevar2(expidlist,refidlist, \
                                       expyear0list,expyear1list,refyear0list,refyear1list,seasonlist, \
                                       wlist, \
                                       varlist,typevarlist,legendlist,colorlist,linestylelist, \
                                       xvaluelist, xtitle, xunits, \
                                       description,code,figlayout) :
#-------------------------------------

    print('***')
#
#   SOME CHECKS : OUTER LOOP
    if ( ( len(expidlist) != len(refidlist) ) \
      or ( len(expidlist) != len(expyear0list) ) \
      or ( len(expidlist) != len(expyear1list)  ) \
      or ( len(expidlist) != len(refyear0list) ) \
      or ( len(expidlist) != len(refyear1list)  ) \
      or ( len(expidlist) != len(seasonlist)  ) \
      or ( len(expidlist) != len(xvaluelist)  ) ) : 
        print('length expidlist    : ', len(expidlist))
        print('length refidlist    : ', len(refidlist))
        print('length expyear0list : ', len(expyear0list))
        print('length expyear1list : ', len(expyear1list))
        print('length refyear0list : ', len(refyear0list))
        print('length refyear1list : ', len(refyear1list))
        print('length seasonlist   : ', len(seasonlist))
        print('length xvaluelist   : ', len(xvaluelist))
        quit()
#
#   SOME CHECKS : INNER LOOP
    nexpid = len(expidlist)
    for iexpid in range(nexpid) : 
        if ( ( len(expidlist[iexpid]) != len(refidlist[   iexpid]) ) \
          or ( len(expidlist[iexpid]) != len(expyear0list[iexpid]) ) \
          or ( len(expidlist[iexpid]) != len(expyear1list[iexpid]) ) \
          or ( len(expidlist[iexpid]) != len(refyear0list[iexpid]) ) \
          or ( len(expidlist[iexpid]) != len(refyear1list[iexpid]) ) \
          or ( len(expidlist[iexpid]) != len(xvaluelist[  iexpid]) ) ) :
            print('length expidlist    ',iexpid,' : ', len(expidlist))
            print('length refidlist    ',iexpid,' : ', len(refidlist))
            print('length expyear0list ',iexpid,' : ', len(expyear0list))
            print('length expyear1list ',iexpid,' : ', len(expyear1list))
            print('length refyear0list ',iexpid,' : ', len(refyear0list))
            print('length refyear1list ',iexpid,' : ', len(refyear1list))
            print('length xvaluelist   ',iexpid,' : ', len(xvaluelist))
            quit()



#    if ( ( len(varlist) != len(typevarlist) ) \
#      or ( len(varlist) != len(legendlist) ) \
#      or ( len(varlist) != len(colorlist) ) \
#      or ( len(varlist) != len(linestylelist) ) ) :
#        print('length varlist      : ', len(varlist))
#        print('length typevarlist  : ', len(typevarlist))
#        print('length legendlist   : ', len(legendlist))
#        print('length colorlist    : ', len(colorlist))
#        print('length linestyllist : ', len(linestylelist))
#
    nvar = len(varlist)
    ntypevar = len(typevarlist)

    print('description = ', description) 

   
    if ( description == 'varcommon' ) :

        if ( len(expidlist) != len (typevarlist) ) : 
            print('length expidlist   : ', len(expidlist))
            print('length typevarlist : ', len(typevarlist))
            quit()

        for var in varlist :

            tmpvarlist=[var] * nexpid    # typevar

            analyseexpdependencesinglevar.analyseexpdependencesinglevar(\
                   expidlist=expidlist,refidlist=refidlist, \
                   expyear0list=expyear0list,expyear1list=expyear1list,refyear0list=refyear0list,refyear1list=refyear1list,seasonlist=seasonlist, \
                   wlist=wlist, \
                   varlist=tmpvarlist,typevarlist=typevarlist,legendlist=legendlist,colorlist=colorlist,linestylelist=linestylelist, \
                   xvaluelist=xvaluelist, xtitle=xtitle, xunits=xunits, \
                   description=description,code=code,figlayout=figlayout)

    elif ( description == 'typevarcommon' ) :

        if ( len(expidlist) != len (varlist) ) :
            print('length expidlist : ', len(expidlist))
            print('length varlist   : ', len(varlist))
            quit()

        for typevar in typevarlist :

            tmptypevarlist=[typevar] * nexpid    # typevar

            analyseexpdependencesinglevar.analyseexpdependencesinglevar(\
                   expidlist=expidlist,refidlist=refidlist, \
                   expyear0list=expyear0list,expyear1list=expyear1list,refyear0list=refyear0list,refyear1list=refyear1list,seasonlist=seasonlist, \
                   wlist=wlist, \
                   varlist=varlist,typevarlist=tmptypevarlist,legendlist=legendlist,colorlist=colorlist,linestylelist=linestylelist, \
                   xvaluelist=xvaluelist, xtitle=xtitle, xunits=xunits, \
                   description=description,code=code,figlayout=figlayout)

    elif ( description == 'varcommon-typevarcommon' \
        or description == 'typevarcommon-varcommon' ) :

        for var in varlist :

           for typevar in typevarlist :

               tmpvarlist     = [var]*nexpid     # var
               tmptypevarlist = [typevar]*nexpid # typevar

               analyseexpdependencesinglevar.analyseexpdependencesinglevar(\
                   expidlist=expidlist,refidlist=refidlist, \
                   expyear0list=expyear0list,expyear1list=expyear1list,refyear0list=refyear0list,refyear1list=refyear1list,seasonlist=seasonlist, \
                   wlist=wlist, \
                   varlist=tmpvarlist,typevarlist=tmptypevarlist,legendlist=legendlist,colorlist=colorlist,linestylelist=linestylelist, \
                   xvaluelist=xvaluelist, xtitle=xtitle, xunits=xunits, \
                   description=description,code=code,figlayout=figlayout)

    elif ( description == '' ) :

        if ( ( len(expidlist) != len(varlist) ) \
          or ( len(expidlist) != len(typevarlist) ) ) :
            print('length expidlist   : ', len(expidlist))
            print('length varlist     : ', len(varlist))
            print('length typevarlist : ', len(typevarlist))
            quit()


        analyseexpdependencesinglevar.analyseexpdependencesinglevar(\
            expidlist=expidlist,refidlist=refidlist, \
            expyear0list=expyear0list,expyear1list=expyear1list,refyear0list=refyear0list,refyear1list=refyear1list,seasonlist=seasonlist, \
            wlist=wlist, \
            varlist=varlist,typevarlist=typevarlist,legendlist=legendlist,colorlist=colorlist,linestylelist=linestylelist, \
            xvaluelist=xvaluelist, xtitle=xtitle, xunits=xunits, \
            description=description,code=code,figlayout=figlayout)






