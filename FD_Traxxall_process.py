import re
import camelot
import calendar
import numpy as np
import pandas as pd

def process_page(pdf_dir,page_number):
    
    tables = camelot.read_pdf(pdf_dir, pages=str(page_number) ,flavor = 'stream', edge_tol=500)
    pd.options.mode.chained_assignment = None
    pd.set_option('display.max_colwidth', None)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.max_rows', None)

    data = []
    for page in (tables):
        data.append(page.df)
    trax = pd.concat(data)
    trax = trax.astype(str)

    trax = trax.rename(columns={0:'Item Code', 1:'Description', 2:'TSNI', 3:'TSOI', 4:'TSRI', 5:'TSI', 6:'CW', 
                                7:'CW+REQ+TOL',8:'time' })

    trax.reset_index(drop=True, inplace =True)

    #Split item code and Description--------------------------------------------------------------------------
    trax.insert(loc=1, column='Item', value=['' for i in range(trax.shape[0])])
    #create id for each unique rows --------------------------------------------------------------------------
    trax.insert(loc=0, column='id', value=['' for i in range(trax.shape[0])])
    #REGULAR NOTES--------------------------------------------------------------------------------------------
    trax.insert(loc=4, column='Regular Notes', value=['' for i in range(trax.shape[0])])
    #ATA Code-------------------------------------------------------------------------------------------------
    trax.insert(loc=5, column='ATA Code', value=['' for i in range(trax.shape[0])])
    #POSITION-------------------------------------------------------------------------------------------------
    trax.insert(loc=6, column='Position', value=['' for i in range(trax.shape[0])])
    #Part and Serial Number-----------------------------------------------------------------------------------
    trax.insert(loc=7, column='Part Number', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=8, column='Serial Number', value=['' for i in range(trax.shape[0])])
    #Tracked by-----------------------------------------------------------------------------------------------
    trax.insert(loc=9, column='Tracked By', value=['' for i in range(trax.shape[0])])
    #Interval-------------------------------------------------------------------------------------------------
    trax.insert(loc=10, column='Interval', value=['' for i in range(trax.shape[0])])
    #Ref col--------------------------------------------------------------------------------------------------
    trax.insert(loc=11, column='Reference', value=['' for i in range(trax.shape[0])])
    #Log------------------------------------------------------------------------------------------------------
    trax.insert(loc=12, column='Log Date', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=13, column='Log Hours', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=14, column='Log Landings', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=15, column='Log Cycles', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=16, column='Log APU(Hrs)', value=['' for i in range(trax.shape[0])])
    #Recurring Value------------------------------------------------------------------------------------------
    trax.insert(loc=17, column='Recurring Months', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=18, column='Recurring Hours', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=19, column='Recurring Landings', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=20, column='Recurring Cycles', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=21, column='Recurring APU(Hrs)', value=['' for i in range(trax.shape[0])])
    #Tolerance Value------------------------------------------------------------------------------------------
    trax.insert(loc=22, column='Tolerance Months', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=23, column='Tolerance Hours', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=24, column='Tolerance Landings', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=25, column='Tolerance Cycles', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=26, column='Tolerance APU(Hrs)', value=['' for i in range(trax.shape[0])])
    #TSNI Value-----------------------------------------------------------------------------------------------
    trax.insert(loc=27, column='TSNI Months', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=28, column='TSNI Hours', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=29, column='TSNI Landings', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=30, column='TSNI Cycles', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=31, column='TSNI APU(Hrs)', value=['' for i in range(trax.shape[0])])
    #TSOI Value-----------------------------------------------------------------------------------------------
    trax.insert(loc=32, column='TSOI Months', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=33, column='TSOI Hours', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=34, column='TSOI Landings', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=35, column='TSOI Cycles', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=36, column='TSOI APU(Hrs)', value=['' for i in range(trax.shape[0])])
    #TSRI Value-----------------------------------------------------------------------------------------------
    trax.insert(loc=37, column='TSRI Months', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=38, column='TSRI Hours', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=39, column='TSRI Landings', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=40, column='TSRI Cycles', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=41, column='TSRI APU(Hrs)', value=['' for i in range(trax.shape[0])])
    #TSI Value------------------------------------------------------------------------------------------------
    trax.insert(loc=42, column='TSI Months', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=43, column='TSI Hours', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=44, column='TSI Landings', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=45, column='TSI Cycles', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=46, column='TSI APU(Hrs)', value=['' for i in range(trax.shape[0])])
    #dates----------------------------------------------------------------------------------------------------
    trax.insert(loc=47, column='index_time', value=['' for i in range(trax.shape[0])])
    trax.insert(loc=48, column='dates', value=['' for i in range(trax.shape[0])])

    #Extract Item code----------------------------------------------------------------------------------------
    match_unique_id = '^([\d]+([-]*[\d]*[\w]*)+[ -]*[\w\.\/ ]* *(\(\d*-*\w*\))*(\w)?(\d)?|[A-Z]+[-\s]?[\d]*([\/\-]+[\d\w ]*)*\s*[A-Za-z]* *[\d\.]*|PKG \w? ?[\d\/]+ Hour(\.)?|SIL\s([\d]*[\w])*[ -]*[\d]*)(\.)?(?=(?:\\n)|$)'
    track_reg = '\d{1,3}\s((A\/F)|(ENG(\d))|(APU)\d*)'
    for i in (trax.index):
        match_itemcode = re.search(match_unique_id, trax['Item Code'][i])
        match_track = re.search(track_reg, trax['Item Code'][i])
        if match_itemcode and not match_track:
            trax['Item'][i] = match_itemcode[0].strip()
            trax['Item Code'][i] = re.sub(match_unique_id, '', trax['Item Code'][i], 1)

    #Description---------------------------------------------------------------------------------------------
    track_reg = '\d{1,3}\s((A\/F)|(ENG(\d))|(APU)\d*)'
    des_in_itemcode_break_reg = '^(\\n).*'
    #Description in item code--------------------------------------------------------------------------------
    for i in (trax.index):
        match_des_in_item = re.search(des_in_itemcode_break_reg, trax['Item Code'][i])
        match_track = re.search(track_reg, trax['Item Code'][i])
        if match_des_in_item and not match_track:   
            trax['Description'][i] = match_des_in_item[0].strip() + ' ' + trax['Description'][i]
            trax['Item Code'][i] = re.sub(des_in_itemcode_break_reg, '', trax['Item Code'][i], 1).strip()

    #description in TSNI/TSOI-------------------------------------------------------------
    des_ts_reg = '^([0-9]{1,3}([,.][0-9]{1,3})?([,.][0-9]{1,2})?)$|^(\d{1,2}\-\w{3}\-\d{4})$'
    index = ('Days', 'Mos', 'Yrs', 'Hrs', 'Ldg', 'Flt', 'Enc', '(APU)', 'ACH', 'RE')
    desc_in_tsni_tsoi = '.*\\n(?:Mos|Days|Yrs|Hrs|Ldg|Enc|Flt|ACH)'

    for i in (trax.index):
        if trax['Description'][i] == ''  and trax['TSNI'][i] != '':
            if not re.search(des_ts_reg, trax['TSNI'][i]) and trax['TSNI'][i] not in index:
                trax['Description'][i] = trax['TSNI'][i]
                trax['TSNI'][i] = ''

        if trax['TSNI'][i] != '':
            match_desc_in_tsni_tsoi = re.search(desc_in_tsni_tsoi, trax['TSNI'][i])
            if match_desc_in_tsni_tsoi:
                trax['Description'][i] = trax['Description'][i] + ' ' + trax['TSNI'][i]
                trax['TSNI'][i] = ''

        if trax['Description'][i] == ''  and trax['TSOI'][i] != '':
            if not re.search(des_ts_reg, trax['TSOI'][i]) and trax['TSOI'][i] not in index:
                trax['Description'][i] = trax['TSOI'][i]
                trax['TSOI'][i] = ''

        if trax['TSOI'][i] != '':
            match_desc_in_tsni_tsoi = re.search(desc_in_tsni_tsoi, trax['TSOI'][i])
            if match_desc_in_tsni_tsoi:
                trax['Description'][i] = trax['Description'][i] + ' ' + trax['TSOI'][i]
                trax['TSOI'][i] = ''
                
    #left in TSNI/TSOI--------------------------------------------------------------------------------------
    for i in (trax.index):
        if trax['Description'][i] != '' and trax['Item Code'][i] == '':
            if 'TSNI' in trax.loc[:,:trax.columns[trax.isin(['Mos', 'Yrs', 'Hrs', 'Ldg', 'RE (-)']).any()][0]].columns[:-1]:
                if trax['TSNI'][i] != '' and not re.search(des_ts_reg, trax['TSNI'][i]) and trax['TSNI'][i] not in index:
                    trax['Item Code'][i] = trax['TSNI'][i]
                    trax['TSNI'][i] = ''

    for i in (trax.index):                
        if trax['Description'][i] != '' and trax['Item Code'][i] == '':          
            if 'TSOI' in trax.loc[:,:trax.columns[trax.isin(['Mos', 'Yrs', 'Hrs', 'Ldg', 'RE (-)']).any()][0]].columns[:-1]:
                if trax['TSOI'][i] != '' and not re.search(des_ts_reg, trax['TSOI'][i]) and trax['TSOI'][i] not in index:
                    trax['Item Code'][i] = trax['TSOI'][i]
                    trax['TSOI'][i] = ''

    #Reference column----------------------------------------------------------------------------------------
    ref_reg = '^(Ref:\s*)[A-Za-z\,]*\s*[\d-]*((Ref\.)\s*Task:\d*[-]+\d*)?|^(Ref\.)\s*Task:\d*[-]+\d*|(Ref\:\d{2}[-]\d{2}[-]\d{2}[\, ]*){1,2}'
    for i in (trax.index):
        ref_match = re.search(ref_reg, trax['Description'][i])
        if ref_match and trax['id'][i] == '' :
            trax['Reference'][i] = ref_match[0]
            trax['Description'][i] = re.sub(ref_reg, '', trax['Description'][i], 1).strip()
            
    for i in (trax.index):
        ref_match = re.search(ref_reg, trax['Item Code'][i])
        if ref_match and trax['id'][i] == '' :
            trax['Reference'][i] = ref_match[0].strip()
            trax['Item Code'][i] = re.sub(ref_reg, '', trax['Item Code'][i], 1).strip()

    # remove redundant data-----------------------------------------------------------------------------------
    for i in (trax.index):
        trax['Item Code'][i] = re.sub('Expiration Date \d{2}\-\w{3}\-\d{4}', '', trax['Item Code'][i])
    #     trax['Item Code'][i] = re.sub('Eff: \d{0,2}[-]*\w{0,3}[-]*\d{0,4} ?(?=(?:\\n)|$| )', '', trax['Item Code'][i])
        trax['Item Code'][i] = re.sub('^(Analyst:)(\w)*(\s)?(\w)*', '', trax['Item Code'][i])
        trax['Item Code'][i] = re.sub('^▼ ?[\d]*(.)*', '', trax['Item Code'][i])
        trax['Description'][i] = re.sub('(?i)[A-Za-z0-9\.\_\%\+\-]+(\@)[A-Za-z0-9\.\-]+\.[A-Za-z]{2,}', '', trax['Description'][i])
    #     trax['Description'][i] = re.sub('Eff: \d{0,2}[-]*\w{0,3}[-]*\d{0,4} ?(?=(?:\\n)|$| )', '', trax['Description'][i])
        trax['Description'][i] = re.sub('^(Generated\:) *\d{1,2}\-\w{3}\-\d{2,4} *\d{1,2}\:\d{1,2} *(PM|AM)', '', trax['Description'][i])
        trax['Item Code'][i] = re.sub('^(Generated\:) *\d{1,2}\-\w{3}\-\d{2,4} *\d{1,2}\:\d{1,2} *(PM|AM)', '', trax['Item Code'][i])

        if trax['Item Code'][i] in ('With', 'SEQ', 'Task No', 'Task No\nDescription', '▼.*','SEQPN/SN',
                                    'SEQ\nPN/SN\nMOC Note or Component Condition','SEQ\nPN/SN', 'SEQ\nPN/SN\nMOC Note or Component Condition\nTSNI',
                                    '[ ]: Manual entry, (): Package, ≠: Masked Due, ≈: Estimated, Δ: Deficient, OVD: Overdue, Tol: Tolerance'):
            trax['Item Code'][i] = ''

        if trax['Item Code'][i] in index:
            trax['index_time'][i] = trax['Item Code'][i]
            trax['Item Code'][i] = ''

        if trax['Description'][i] in ('With', 'PN/SN', 'Description', 'Owner/Operator: Team Aero Team Aero', 'TSNI', 'TSOI', 'MOC Note or Component Condition\nTSNI\nTSOI',
                                    'MOC Note or Component Condition', 'PN/SN\nMOC Note or Component Condition'):
            trax['Description'][i] = ''

    #     if trax['Description'][i] in index:
    #         trax['index_time'][i] = trax['Description'][i]
    #         trax['Description'][i] = ''

        if 'TSNI' in trax.columns and trax['TSNI'][i] == 'MOC Note or Component Condition':
            trax['TSNI'][i] = ''

        if 'TSOI' in trax.columns and trax['TSOI'][i] == 'TSNI\nTSOI\nTSRI\nTSI':
            trax['TSOI'][i] = ''

        if 'TSRI' in trax.columns and trax['TSRI'][i] == 'CW':
            trax['TSRI'][i] = ''

        if 'TSI' in trax.columns and trax['TSI'][i] == 'REQ':
            trax['TSI'][i] = ''

        if 'CW' in trax.columns and trax['CW'][i] == 'TOL':
            trax['CW'][i] = ''

        if 'CW+REQ+TOL' in trax.columns and trax['CW+REQ+TOL'][i] in ('Categories', 'DUE'):
            trax['CW+REQ+TOL'][i] = ''
            
        if 'time' in trax.columns and trax['time'][i] in ('Time', 'Remaining'):
            trax['time'][i] = ''

    trax = trax.replace('nan', '')
    #Remove page numbers--------------------------------------------------------------------------------------
    page_num_reg = '^\d{1,3}\/\d{1,3}$'
    for i in (trax.index):
        if trax['Description'][i] != '':
            match_page_num = re.search(page_num_reg, trax['Description'][i])
            if match_page_num and (trax.drop(['Description'], axis = 1)=='').all(axis =1)[i]:
                trax['Description'][i] = re.sub(page_num_reg, '', trax['Description'][i])

    #create id for each unique rows --------------------------------------------------------------------------
    find_id_reg = '^(RE( ?\(.*\))?|T( ?\(.*\))?|(N\/N)( ?\(.*\))?)($|\\n|\s)'
    for i in (trax.index):
        if trax['id'][i] == '':
    #         if trax['Description'][i] != ''  and trax['Item Code'][i] == '' :
            if any(trax.loc[i][trax.columns.get_loc('dates'):].str.match(find_id_reg)):
                trax['id'][i] = i

    #POSITION-----------------------------------------------------------------------------------------------
    pos_reg = '^(?:Left\s?(?:bottom|Fwd|inboard|outboard|middle|No\.\s?\d+|center|aft)?\s?(?:Outboard|Inboard)?|Right ?(?:wing|Fwd|Aft|inboard|outboard|middle|No\.\s?\d+|center)?\s?(?:Outboard|Inboard)?|Cockpit|Forward|Mid[ \-]*(?:Right|Left)?|Inboard|Outboard|Top center|Top|Bottom|(?:Divan\s-\sNo\.\s?\d+)|Elevator\s-\sLeft|Elevator-\sRight|No\.\s?\d{1,2}|Pilot|Copilot|3rd\sCrewmember|Lower[\s\-]*(?:left|Right)?|Upper[\s\-]*(?:left|Right)?|Fwd[\s\-]*(?:upper|lower|left|Right|(?:\s?No\.\s?\d+))?|Center\s?(?:fuse|compartment)?|Aileron|Elevator|Rudder|Aft\s?(?:Fuse-Top|fuse|(?:[\s\-]*(Right|Left|(?:\s?No\.\s?\d+))?))?|Nose|Divan|Tailcone|Rear\s?(?:fuse)?|Red|Green|Aft\sFuse-Top|StandBy|Cabin(et)?(?:(?:[\s\-]*(?:Left|Right))|(?:\s?No\.\s?\d+))?|Galley|Lavatory|Jumpseat|APU|Cabinet|Observer)(?:$|\\n)'
    #Position in TSNI---------------------------------------------------------------------------------------
    for i in (trax.index):
        match_desc_pos_tsni = re.search(pos_reg, trax['TSNI'][i].strip(), re.IGNORECASE)
        if match_desc_pos_tsni:
            trax['Position'][i] = match_desc_pos_tsni[0].strip()
            trax['TSNI'][i] = re.sub(match_desc_pos_tsni.group(), '', trax['TSNI'][i], 1).strip()

    #Position in Item Code---------------------------------------------------------------------------------
    for i in (trax.index):
        if trax['id'][i] == '':
            match_item_pos = re.search(pos_reg, trax['Item Code'][i].strip(), re.IGNORECASE)
            if match_item_pos:
                trax['Position'][i] = match_item_pos[0].strip()
                trax['Item Code'][i] = re.sub(match_item_pos.group(), '', trax['Item Code'][i], 1).strip()
                
            if '\n' in trax['Item Code'][i]:
                match_break_pos_item = re.search(pos_reg, re.search('((\\n).*)' ,trax['Item Code'][i])[0].strip(), re.IGNORECASE)
                if match_break_pos_item:  
                    trax['Position'][i] = match_break_pos_item[0].strip()
                    trax['Item Code'][i] = re.sub(match_break_pos_item.group(), '', trax['Item Code'][i], 1).strip()
                    
    #Position in Desc----------------------------------------------------------------------------------------
    for i in (trax.index):
        if trax['id'][i] == '':
            match_desc_pos = re.search(pos_reg, trax['Description'][i].strip(), re.IGNORECASE)
            if match_desc_pos : 
                trax['Position'][i] = match_desc_pos[0].strip()
                trax['Description'][i] = re.sub(match_desc_pos.group(), '', trax['Description'][i], 1).strip()
            
            if '\n' in trax['Description'][i] :
                match_break_pos_desc = re.search(pos_reg, re.search('((\\n).*)' ,trax['Description'][i])[0].strip(), re.IGNORECASE)
                if match_break_pos_desc:
                    trax['Position'][i] = match_break_pos_desc[0].strip()
                    trax['Description'][i] = re.sub(match_break_pos_desc.group(), '', trax['Description'][i], 1).strip()

    #Interval-------------------------------------------------------------------------------------------------------
    inter_reg = '\((?:Manual|Tol\.) Adjustment: [\-]*\d{1,4}[,.]*\d{0,4}[\w ]*\)'
    inter_reg_num = '(?:[\-]?\d{1,4}[,.]?\d{0,3}(?:\s)?(?:d|Flt|Hrs)?(?=(?:\)))|(?<=(\((?:Manual)\s(?:Adjustment:) ))[\-]?\d{1,4}[,.]?\d{0,3}(?:\s)?(?:d|Flt|Hrs)?(?=(?:\))))'
    for i in (trax.index):
        match_inter = re.search(inter_reg, trax['Description'][i])
        match_inter_item = re.search(inter_reg, trax['Item Code'][i])
        
        if match_inter:
            match_inter_num = re.search(inter_reg_num, match_inter[0])
            if match_inter_num: 
                trax['Interval'][i] = match_inter_num[0].strip()
                trax['Description'][i] = re.sub(inter_reg, '', trax['Description'][i], 1).strip()

        if trax['Interval'][i] == '' and match_inter_item:
            match_inter_num_item = re.search(inter_reg_num, match_inter_item[0])
            if match_inter_num_item: 
                trax['Interval'][i] = match_inter_num_item[0].strip()
                trax['Item Code'][i] = re.sub(inter_reg, '', trax['Item Code'][i], 1).strip()

    #find index_dates in description----------------------------------------------------------------------------
    date_in_desc = '(?:[0-9]{1,3}(?:[,.][0-9]{1,3})?(?:[,.][0-9]{1,2})?(?:\\n))?(?:Mos|Days|Yrs|Hrs|Ldg|Enc|Flt|ACH)'
    for i in (trax.index):
        match_date_in_desc = re.search(date_in_desc, trax['Description'][i])
        if trax['index_time'][i] == '' and match_date_in_desc:
            trax['index_time'][i] = match_date_in_desc[0]
            trax['Description'][i] = re.sub(match_date_in_desc[0], '', trax['Description'][i]).strip()

    #find index_dates in Item-----------------------------------------------------------------------------------    
    only_date_in_desc = '^((?:\d{2}\-\w{3}\-\d{4})|(?:[0-9]{1,3}(?:[,.][0-9]{1,3})?(?:[,.][0-9]{1,2})?))$'
    index_reg = '(?:Mos|Days|Yrs|Hrs|Ldg|Enc|Flt|ACH)'
    for i in (trax.index):    
        match_date_in_desc = re.search(only_date_in_desc, trax['Description'][i])
        match_index_in_item = re.search(index_reg, trax['Item'][i])
        if trax['index_time'][i] == '' and match_index_in_item and match_date_in_desc:
            trax['index_time'][i] = match_index_in_item[0]
            trax['dates'][i] = trax['dates'][i] + '\n' + match_date_in_desc[0]
            trax['Description'][i] = re.sub(match_date_in_desc[0], '', trax['Description'][i])
            trax['Item'][i] = re.sub(match_index_in_item[0], '', trax['Item'][i])

    #find index_dates in Item Code-----------------------------------------------------------------------------------    
    only_date_in_desc = '^((?:\d{2}\-\w{3}\-\d{4})|(?:[0-9]{1,3}(?:[,.][0-9]{1,3})?(?:[,.][0-9]{1,2})?))$'
    index_reg = '(?:Mos|Days|Yrs|Hrs|Ldg|Enc|Flt|ACH)'
    for i in (trax.index):    
        match_date_in_desc = re.search(only_date_in_desc, trax['Description'][i])
        match_index_in_item = re.search(index_reg, trax['Item Code'][i])
        if trax['index_time'][i] == '' and match_index_in_item and match_date_in_desc:
            trax['index_time'][i] = match_index_in_item[0]
            trax['dates'][i] = trax['dates'][i] + '\n' + match_date_in_desc[0]
            trax['Description'][i] = re.sub(match_date_in_desc[0], '', trax['Description'][i])
            trax['Item Code'][i] = re.sub(match_index_in_item[0], '', trax['Item Code'][i])
            
    #join all data desc/item/item code---------------------------------------------------------------------
    for i in (trax.index[trax['id'][trax['id'] !=''].iloc[0]:]):
        if trax['id'][i] == '' and trax['Description'][i] !='':
            trax['Item'][i] = trax['Item'][i] + ' ' + trax['Description'][i]
            trax['Description'][i] = ''
            
        if trax['id'][i] == '' and trax['Item'][i] !='':
            trax['Item Code'][i] = trax['Item Code'][i] + ' ' + trax['Item'][i]
            trax['Item'][i] = ''
            
    for i in (trax.index[trax['id'][trax['id'] !=''].iloc[0]:]):        
        while trax['id'][i] == '' :
            trax['Item Code'][i-1] = trax['Item Code'][i-1].strip() + ' ' + trax['Item Code'][i].strip()
            trax['Item Code'][i] = ''
            i -= 1        

    #Regular Notes-----------------------------------------------------------------------------------
    note_reg = '\(NOTE:(.)*\.*\)$'
    #Look for Notes in Description-------------------------------------------------------------------                    
    for i in (trax.index):           
        match_note_desc_full = re.search(note_reg, trax['Item Code'][i].strip(), re.IGNORECASE)
        if match_note_desc_full:
            trax['Regular Notes'][i] = match_note_desc_full[0].strip()
            trax['Item Code'][i] = re.sub(note_reg, '' ,trax['Item Code'][i].strip())

    #left note--------------------------------------------------------------------------------------------
    left_note_reg = '(Left|Right|No\.)?((\d){1,3}(\-)){3}(\d){1,2}[A-Z](\/(\d){1,3}(\w){0,3})?|(PKG \w? ?[\d\/]+ Hour(\.)?)|((C\/W )?(BY )?AIRCRAFT (MAINTAINED )?USING LATEST ((\d\-\d{2})|AFM REV\.\d* DATED \d{0,2}\/\d{0,2}\/\d{0,4}))|(Restored Date \d{0,2}\-\w{3}\-\d{0,4})|\(SOURCE\:.*\)|Eff: \d{0,2}[-]*\w{0,3}[-]*\d{0,4} ?(Not Applicable|Complied)?((\\n)?(C\/W )?(BY )?AIRCRAFT (MAINTAINED )?USING LATEST ((\d\-\d{2})|AFM REV\.\d* DATED \d{0,2}\/\d{0,2}\/\d{0,4}))?|(Restored Date \d{0,2}\-\w{3}\-\d{0,4})(?=(?:\\n)|$| )|(Time at install\:)'
    left_desc = '^.* (?=(\d{1,3}\s((A\/F)|(ENG(\d))|(APU)\d*)))'
    #Tracked by--------------------------------------------------------------------------------------
    track_reg = '\d{1,3}\s((A\/F)|(ENG(\d))|(APU)\d*)'
    #Part and Serial Number--------------------------------------------------------------------------
    pn_reg = '((?<!\S)|^)((?<!(Rev\. ))(?:[A-Z]*(?:\-)?(?:\d)+[\/\-]?[A-Z]*){2,3}|(Unknown)|(PN))((?!\S)|$)'
    sn_reg = '((?<!\S)|^)((?<!(Rev\. ))(?:[A-Z]*(?:\-)?[A-Z]*(?:\d)+[\/\-]?[A-Z]*){2,3}|(Unknown)|(SN))((?!\S)|$)'

    trax['Item Code'] = trax['Item Code'].replace(np.nan, '')
            
    for i in (trax.index):
        matches_left_note = re.search(left_note_reg, trax['Item Code'][i], re.IGNORECASE)
        if matches_left_note:
            trax['Regular Notes'][i] = trax['Regular Notes'][i] + ' ' + matches_left_note[0]
            trax['Item Code'][i] = re.sub(left_note_reg, '' ,trax['Item Code'][i], 1).strip()

    for i in (trax.index):
        matches_left_desc = re.search(left_desc, trax['Item Code'][i], re.IGNORECASE)
        if matches_left_desc:
            trax['Description'][i] = trax['Description'][i] + ' ' + matches_left_desc[0].strip()
            trax['Item Code'][i] = re.sub(left_desc, '' ,trax['Item Code'][i], 1).strip()

    for i in (trax.index):
        matches_track_desc = re.search(track_reg, trax['Item Code'][i])
        if matches_track_desc:
            trax['Tracked By'][i] = matches_track_desc[0].strip()
            trax['Item Code'][i] = re.sub(track_reg, '' ,trax['Item Code'][i], 1).strip()

        matches_pn_desc = re.search(pn_reg, trax['Item Code'][i])
        if matches_pn_desc:
            trax['Part Number'][i] = matches_pn_desc[0].strip()
            trax['Item Code'][i] = re.sub(pn_reg, '', trax['Item Code'][i], 1).strip()
            
        matches_sn_desc = re.search(sn_reg, trax['Item Code'][i])
        if matches_sn_desc:
            trax['Serial Number'][i] = matches_sn_desc[0].strip()
            trax['Item Code'][i] = re.sub(sn_reg, '', trax['Item Code'][i], 1).strip()

    #Define tracked by column values-------------------------------------------------------------------------------
    for i in (trax.index):
        trax['Tracked By'][i] = re.sub('A\/F', 'Airframe', trax['Tracked By'][i])
        trax['Tracked By'][i] = re.sub('ENG', 'Engine ', trax['Tracked By'][i])     

    #Separate Notes and Positions-------------------------------------------------------------------
    com_pos_note = '(No\.)((\d){1,3}(\-)){3}(\d){1,2}[A-Z](\/(\d){1,3}(\w){0,3})?'
    com_pos = '(No\.)(\d){1,2}'
    for i in (trax.index):
        match_com_pos_note = re.search(com_pos_note, trax['Regular Notes'][i])
        if match_com_pos_note:
            if trax['Position'][i] == '':
                match_com_pos = re.search(com_pos, trax['Regular Notes'][i])
                trax['Position'][i] = match_com_pos[0]
                trax['Regular Notes'][i] = re.sub(match_com_pos.group(), '', trax['Regular Notes'][i])

    #Attach whatever left to Notes--------------------------------------------------------------------
    #Fix messy Notes----------------------------------------------------------------------------------
    for i in (trax.index):
        if trax['Item Code'][i] != '':
            find_not_note = re.search('Not', trax['Item Code'][i])
            find_app_note = re.search('Applicable', trax['Item Code'][i])
            if  find_not_note and find_app_note:
                trax['Item Code'][i] = re.sub('Not',' ' ,trax['Item Code'][i])
                trax['Item Code'][i] = re.sub('Applicable','Not Applicable' ,trax['Item Code'][i])
                
            trax['Regular Notes'][i] = trax['Regular Notes'][i] + ' ' + trax['Item Code'][i]
            trax['Item Code'][i] = ''
            
        trax['Regular Notes'][i] = re.sub('\n',' ' ,trax['Regular Notes'][i])
        trax['Regular Notes'][i] = re.sub('Complied CLOSED With','Complied With CLOSED' ,trax['Regular Notes'][i])

    #Capitalize Descriptiona dn Note columns and remove null rows------------------------------------------------
    trax['Description'] = trax['Description'].str.upper()
    trax['Regular Notes'] = trax['Regular Notes'].str.upper()
    trax = trax.loc[~(trax == '').all(axis=1)]
    trax.reset_index(drop=True, inplace =True)

    #Extracting ATA codes----------------------------------------------------------------------------------------
    ata_reg = '^\d{1,2}'
    for i in (trax.index):
        match_ata = re.search(ata_reg, trax['Tracked By'][i])
        if match_ata:
            trax['ATA Code'][i] = match_ata[0]
            trax['Tracked By'][i] = re.sub('^\d*', '', trax['Tracked By'][i])

    #TSNI/TSOI/TSRI/TSI regexes
    ts_mos_reg = '((?<=\\n)|^)[0-9]{1,3}((?=\\n)|$)'
    ts_hrs_reg = '(?![\+])\d{1,3}(?:[,]\d{1,3})?(?:[.]\d{1,2})?(?!\%)'
    ts_ldg_reg = '(?![\+])\d{1,3}(?:[,][0-9]{0,3})?(?!\%)'
    ts_flt_reg = '(?![\+])\d{1,3}(?:[,][0-9]{0,3})?(?!\%)'
    ts_hrs_apu_reg = '(?![\+])\d{1,3}(?:[,]\d{1,3})?(?:[.]\d{1,2})?(?!\%)'

    #TSNI --------------------------------------------------------------------------------------------------------------------------
    for i in (trax.index):
        if 'TSNI' in trax.columns:
            for column in trax.columns[trax.columns.get_loc('dates')+1:]:
                if trax.columns.get_loc('TSNI') <= trax.columns.get_loc(column):

                    if trax[column][i] in ['Mos', 'Days', 'Yrs'] or any('\n' + unit in trax[column][i] for unit in ['Mos', 'Days', 'Yrs']):
                        matches_tsni_mos = re.search(ts_mos_reg, trax['TSNI'][i])
                        if matches_tsni_mos:
                            trax['TSNI Months'][i] = matches_tsni_mos[0].strip()
                            trax['TSNI'][i] = re.sub(matches_tsni_mos[0], '', trax['TSNI'][i]).strip()

                    elif any(unit in trax['index_time'][i] for unit in ['Mos', 'Days', 'Yrs']) and trax['TSNI Months'][i] == '':
                        matches_tsni_mos_att = re.search(ts_mos_reg, trax['index_time'][i])
                        if matches_tsni_mos_att:
                            trax['TSNI Months'][i] = matches_tsni_mos_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsni_mos_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] in ['Hrs', 'ACH'] or any('\n' + unit in trax[column][i] for unit in ['Hrs', 'ACH']):
                        matches_tsni_Hrs = re.search(ts_hrs_reg, trax['TSNI'][i])
                        if matches_tsni_Hrs:
                            trax['TSNI Hours'][i] = matches_tsni_Hrs[0].strip()
                            trax['TSNI'][i] = re.sub(matches_tsni_Hrs[0], '', trax['TSNI'][i]).strip()  

                    elif any(unit in trax['index_time'][i] for unit in ['Hrs', 'ACH']) and trax['TSNI Hours'][i] == '':
                        matches_tsni_Hrs_att = re.search(ts_hrs_reg, trax['index_time'][i])
                        if matches_tsni_Hrs_att:
                            trax['TSNI Hours'][i] = matches_tsni_Hrs_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsni_Hrs_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] == 'Ldg' or '\nLdg' in trax[column][i]:
                        matches_tsni_Ldg = re.search(ts_ldg_reg, trax['TSNI'][i])
                        if matches_tsni_Ldg:
                            trax['TSNI Landings'][i] = matches_tsni_Ldg[0].strip()
                            trax['TSNI'][i] = re.sub(matches_tsni_Ldg[0], '', trax['TSNI'][i]).strip()

                    elif 'Ldg' in trax['index_time'][i] and trax['TSNI Landings'][i] == '':
                        matches_tsni_Ldg_att = re.search(ts_ldg_reg, trax['index_time'][i])
                        if matches_tsni_Ldg_att:
                            trax['TSNI Landings'][i] = matches_tsni_Ldg_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsni_Ldg_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] in ['Flt', 'Enc'] or any('\n' + unit in trax[column][i] for unit in ['Flt', 'Enc']):
                        matches_tsni_Flt = re.search(ts_flt_reg, trax['TSNI'][i])
                        if matches_tsni_Flt:
                            trax['TSNI Cycles'][i] = matches_tsni_Flt[0].strip()
                            trax['TSNI'][i] = re.sub(matches_tsni_Flt[0], '', trax['TSNI'][i]).strip()

                    elif ('Flt' in trax['index_time'][i] or 'Enc' in trax['index_time'][i]) and trax['TSNI Cycles'][i] == '':
                        matches_tsni_Flt_att = re.search(ts_flt_reg, trax['index_time'][i])
                        if matches_tsni_Flt_att:
                            trax['TSNI Cycles'][i] = matches_tsni_Flt_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsni_Flt_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif (trax[column][i] == '(APU)' and trax[column][i-2] == 'Hrs') or ('\n(APU)' in trax[column][i] and '\nHrs' in trax[column][i-2]):
                        matches_tsni_Hrs_apu = re.search(ts_hrs_apu_reg, trax['TSNI'][i-1])
                        if matches_tsni_Hrs_apu:
                            trax['TSNI APU(Hrs)'][i] = matches_tsni_Hrs_apu[0].strip()
                            trax['TSNI'][i] = re.sub(matches_tsni_Hrs_apu[0], '', trax['TSNI'][i]).strip()

                    elif '(APU)' in trax['index_time'][i] and 'Hrs' in trax['index_time'][i-2] and trax['TSNI APU(Hrs)'][i] == '':
                        matches_tsni_Hrs_apu_att = re.search(ts_hrs_apu_reg, trax['index_time'][i-1])
                        if matches_tsni_Hrs_apu_att:
                            trax['TSNI APU(Hrs)'][i] = matches_tsni_Hrs_apu_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsni_Hrs_apu_att[0], '', trax['index_time'][i]).strip()

    #TSOI ---------------------------------------------------------------------------------------------------------------------------
    for i in (trax.index):
        if 'TSOI' in trax.columns:
            for column in trax.columns[trax.columns.get_loc('dates')+1:]:
                if trax.columns.get_loc('TSOI') <= trax.columns.get_loc(column):

                    if trax[column][i] in ['Mos', 'Days', 'Yrs'] or any('\n' + unit in trax[column][i] for unit in ['Mos', 'Days', 'Yrs']):
                        matches_tsoi_mos = re.search(ts_mos_reg, trax['TSOI'][i])
                        if matches_tsoi_mos:
                            trax['TSOI Months'][i] = matches_tsoi_mos[0].strip()
                            trax['TSOI'][i] = re.sub(matches_tsoi_mos[0], '', trax['TSOI'][i]).strip()

                    elif any(unit in trax['index_time'][i] for unit in ['Mos', 'Days', 'Yrs']) and trax['TSOI Months'][i] == '':
                        matches_tsoi_mos_att = re.search(ts_mos_reg, trax['index_time'][i])
                        if matches_tsoi_mos_att:
                            trax['TSOI Months'][i] = matches_tsoi_mos_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsoi_mos_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] in ['Hrs', 'ACH'] or any('\n' + unit in trax[column][i] for unit in ['Hrs', 'ACH']):
                        matches_tsoi_Hrs = re.search(ts_hrs_reg, trax['TSOI'][i])
                        if matches_tsoi_Hrs:
                            trax['TSOI Hours'][i] = matches_tsoi_Hrs[0].strip()
                            trax['TSOI'][i] = re.sub(matches_tsoi_Hrs[0], '', trax['TSOI'][i]).strip()  

                    elif any(unit in trax['index_time'][i] for unit in ['Hrs', 'ACH']) and trax['TSOI Hours'][i] == '':
                        matches_tsoi_Hrs_att = re.search(ts_hrs_reg, trax['index_time'][i])
                        if matches_tsoi_Hrs_att:
                            trax['TSOI Hours'][i] = matches_tsoi_Hrs_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsoi_Hrs_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] == 'Ldg' or '\nLdg' in trax[column][i]:
                        matches_tsoi_Ldg = re.search(ts_ldg_reg, trax['TSOI'][i])
                        if matches_tsoi_Ldg:
                            trax['TSOI Landings'][i] = matches_tsoi_Ldg[0].strip()
                            trax['TSOI'][i] = re.sub(matches_tsoi_Ldg[0], '', trax['TSOI'][i]).strip()

                    elif 'Ldg' in trax['index_time'][i] and trax['TSOI Landings'][i] == '':
                        matches_tsoi_Ldg_att = re.search(ts_ldg_reg, trax['index_time'][i])
                        if matches_tsoi_Ldg_att:
                            trax['TSOI Landings'][i] = matches_tsoi_Ldg_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsoi_Ldg_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] in ['Flt', 'Enc'] or any('\n' + unit in trax[column][i] for unit in ['Flt', 'Enc']):
                        matches_tsoi_Flt = re.search(ts_flt_reg, trax['TSOI'][i])
                        if matches_tsoi_Flt:
                            trax['TSOI Cycles'][i] = matches_tsoi_Flt[0].strip()
                            trax['TSOI'][i] = re.sub(matches_tsoi_Flt[0], '', trax['TSOI'][i]).strip()

                    elif ('Flt' in trax['index_time'][i] or 'Enc' in trax['index_time'][i]) and trax['TSOI Cycles'][i] == '':
                        matches_tsoi_Flt_att = re.search(ts_flt_reg, trax['index_time'][i])
                        if matches_tsoi_Flt_att:
                            trax['TSOI Cycles'][i] = matches_tsoi_Flt_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsoi_Flt_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif (trax[column][i] == '(APU)' and trax[column][i-2] == 'Hrs') or ('\n(APU)' in trax[column][i] and '\nHrs' in trax[column][i-2]):
                        matches_tsoi_Hrs_apu = re.search(ts_hrs_apu_reg, trax['TSOI'][i-1])
                        if matches_tsoi_Hrs_apu:
                            trax['TSOI APU(Hrs)'][i] = matches_tsoi_Hrs_apu[0].strip()
                            trax['TSOI'][i] = re.sub(matches_tsoi_Hrs_apu[0], '', trax['TSOI'][i]).strip()

                    elif '(APU)' in trax['index_time'][i] and 'Hrs' in trax['index_time'][i-2] and trax['TSOI APU(Hrs)'][i] == '':
                        matches_tsoi_Hrs_apu_att = re.search(ts_hrs_apu_reg, trax['index_time'][i-1])
                        if matches_tsoi_Hrs_apu_att:
                            trax['TSOI APU(Hrs)'][i] = matches_tsoi_Hrs_apu_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsoi_Hrs_apu_att[0], '', trax['index_time'][i]).strip()

    #TSRI ----------------------------------------------------------------------------------------------------------------------------
    for i in (trax.index):
        if 'TSRI' in trax.columns:
            for column in trax.columns[trax.columns.get_loc('dates')+1:]:
                if trax.columns.get_loc('TSRI') <= trax.columns.get_loc(column):

                    if trax[column][i] in ['Mos', 'Days', 'Yrs'] or any('\n' + unit in trax[column][i] for unit in ['Mos', 'Days', 'Yrs']):
                        matches_tsri_mos = re.search(ts_mos_reg, trax['TSRI'][i])
                        if matches_tsri_mos:
                            trax['TSRI Months'][i] = matches_tsri_mos[0].strip()
                            trax['TSRI'][i] = re.sub(matches_tsri_mos[0], '', trax['TSRI'][i]).strip()

                    elif any(unit in trax['index_time'][i] for unit in ['Mos', 'Days', 'Yrs']) and trax['TSRI Months'][i] == '':
                        matches_tsri_mos_att = re.search(ts_mos_reg, trax['index_time'][i])
                        if matches_tsri_mos_att:
                            trax['TSRI Months'][i] = matches_tsri_mos_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsri_mos_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] in ['Hrs', 'ACH'] or any('\n' + unit in trax[column][i] for unit in ['Hrs', 'ACH']):
                        matches_tsri_Hrs = re.search(ts_hrs_reg, trax['TSRI'][i])
                        if matches_tsri_Hrs:
                            trax['TSRI Hours'][i] = matches_tsri_Hrs[0].strip()
                            trax['TSRI'][i] = re.sub(matches_tsri_Hrs[0], '', trax['TSRI'][i]).strip()  

                    elif any(unit in trax['index_time'][i] for unit in ['Hrs', 'ACH']) and trax['TSRI Hours'][i] == '':
                        matches_tsri_Hrs_att = re.search(ts_hrs_reg, trax['index_time'][i])
                        if matches_tsri_Hrs_att:
                            trax['TSRI Hours'][i] = matches_tsri_Hrs_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsri_Hrs_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] == 'Ldg' or '\nLdg' in trax[column][i]:
                        matches_tsri_Ldg = re.search(ts_ldg_reg, trax['TSRI'][i])
                        if matches_tsri_Ldg:
                            trax['TSRI Landings'][i] = matches_tsri_Ldg[0].strip()
                            trax['TSRI'][i] = re.sub(matches_tsri_Ldg[0], '', trax['TSRI'][i]).strip()

                    elif 'Ldg' in trax['index_time'][i] and trax['TSRI Landings'][i] == '':
                        matches_tsri_Ldg_att = re.search(ts_ldg_reg, trax['index_time'][i])
                        if matches_tsri_Ldg_att:
                            trax['TSRI Landings'][i] = matches_tsri_Ldg_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsri_Ldg_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] in ['Flt', 'Enc'] or any('\n' + unit in trax[column][i] for unit in ['Flt', 'Enc']):
                        matches_tsri_Flt = re.search(ts_flt_reg, trax['TSRI'][i])
                        if matches_tsri_Flt:
                            trax['TSRI Cycles'][i] = matches_tsri_Flt[0].strip()
                            trax['TSRI'][i] = re.sub(matches_tsri_Flt[0], '', trax['TSRI'][i]).strip()

                    elif ('Flt' in trax['index_time'][i] or 'Enc' in trax['index_time'][i]) and trax['TSRI Cycles'][i] == '':
                        matches_tsri_Flt_att = re.search(ts_flt_reg, trax['index_time'][i])
                        if matches_tsri_Flt_att:
                            trax['TSRI Cycles'][i] = matches_tsri_Flt_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsri_Flt_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif (trax[column][i] == '(APU)' and trax[column][i-2] == 'Hrs') or ('\n(APU)' in trax[column][i] and '\nHrs' in trax[column][i-2]):
                        matches_tsri_Hrs_apu = re.search(ts_hrs_apu_reg, trax['TSRI'][i-1])
                        if matches_tsri_Hrs_apu:
                            trax['TSRI APU(Hrs)'][i] = matches_tsri_Hrs_apu[0].strip()
                            trax['TSRI'][i] = re.sub(matches_tsri_Hrs_apu[0], '', trax['TSRI'][i]).strip()

                    elif '(APU)' in trax['index_time'][i] and 'Hrs' in trax['index_time'][i-2] and trax['TSRI APU(Hrs)'][i] == '':
                        matches_tsri_Hrs_apu_att = re.search(ts_hrs_apu_reg, trax['index_time'][i-1])
                        if matches_tsri_Hrs_apu_att:
                            trax['TSRI APU(Hrs)'][i] = matches_tsri_Hrs_apu_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsri_Hrs_apu_att[0], '', trax['index_time'][i]).strip()

    #TSI ------------------------------------------------------------------------------
    for i in (trax.index):
        for column in trax.columns[trax.columns.get_loc('dates')+1:]:
            if 'TSI' in trax.columns:
                if trax.columns.get_loc('TSI') <= trax.columns.get_loc(column):

                    if trax[column][i] in ['Mos', 'Days', 'Yrs'] or any('\n' + unit in trax[column][i] for unit in ['Mos', 'Days', 'Yrs']):
                        matches_tsi_mos = re.search(ts_mos_reg, trax['TSI'][i])
                        if matches_tsi_mos:
                            trax['TSI Months'][i] = matches_tsi_mos[0].strip()
                            trax['TSI'][i] = re.sub(matches_tsi_mos[0], '', trax['TSI'][i]).strip()

                    elif any(unit in trax['index_time'][i] for unit in ['Mos', 'Days', 'Yrs']) and trax['TSI Months'][i] == '':
                        matches_tsi_mos_att = re.search(ts_mos_reg, trax['index_time'][i])
                        if matches_tsi_mos_att:
                            trax['TSI Months'][i] = matches_tsi_mos_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsi_mos_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] in ['Hrs', 'ACH'] or any('\n' + unit in trax[column][i] for unit in ['Hrs', 'ACH']):
                        matches_tsi_Hrs = re.search(ts_hrs_reg, trax['TSI'][i])
                        if matches_tsi_Hrs:
                            trax['TSI Hours'][i] = matches_tsi_Hrs[0].strip()
                            trax['TSI'][i] = re.sub(matches_tsi_Hrs[0], '', trax['TSI'][i]).strip()  

                    elif any(unit in trax['index_time'][i] for unit in ['Hrs', 'ACH']) and trax['TSI Hours'][i] == '':
                        matches_tsi_Hrs_att = re.search(ts_hrs_reg, trax['index_time'][i])
                        if matches_tsi_Hrs_att:
                            trax['TSI Hours'][i] = matches_tsi_Hrs_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsi_Hrs_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] == 'Ldg' or '\nLdg' in trax[column][i]:
                        matches_tsi_Ldg = re.search(ts_ldg_reg, trax['TSI'][i])
                        if matches_tsi_Ldg:
                            trax['TSI Landings'][i] = matches_tsi_Ldg[0].strip()
                            trax['TSI'][i] = re.sub(matches_tsi_Ldg[0], '', trax['TSI'][i]).strip()

                    elif 'Ldg' in trax['index_time'][i] and trax['TSI Landings'][i] == '':
                        matches_tsi_Ldg_att = re.search(ts_ldg_reg, trax['index_time'][i])
                        if matches_tsi_Ldg_att:
                            trax['TSI Landings'][i] = matches_tsi_Ldg_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsi_Ldg_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif trax[column][i] in ['Flt', 'Enc'] or any('\n' + unit in trax[column][i] for unit in ['Flt', 'Enc']):
                        matches_tsi_Flt = re.search(ts_flt_reg, trax['TSI'][i])
                        if matches_tsi_Flt:
                            trax['TSI Cycles'][i] = matches_tsi_Flt[0].strip()
                            trax['TSI'][i] = re.sub(matches_tsi_Flt[0], '', trax['TSI'][i]).strip()

                    elif ('Flt' in trax['index_time'][i] or 'Enc' in trax['index_time'][i]) and trax['TSI Cycles'][i] == '':
                        matches_tsi_Flt_att = re.search(ts_flt_reg, trax['index_time'][i])
                        if matches_tsi_Flt_att:
                            trax['TSI Cycles'][i] = matches_tsi_Flt_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsi_Flt_att[0], '', trax['index_time'][i]).strip()

        #--------------------------------------------------------------------------------------
                    elif (trax[column][i] == '(APU)' and trax[column][i-2] == 'Hrs') or ('\n(APU)' in trax[column][i] and '\nHrs' in trax[column][i-2]):
                        matches_tsi_Hrs_apu = re.search(ts_hrs_apu_reg, trax['TSI'][i-1])
                        if matches_tsi_Hrs_apu:
                            trax['TSI APU(Hrs)'][i] = matches_tsi_Hrs_apu[0].strip()
                            trax['TSI'][i] = re.sub(matches_tsi_Hrs_apu[0], '', trax['TSI'][i]).strip()

                    elif '(APU)' in trax['index_time'][i] and 'Hrs' in trax['index_time'][i-2] and trax['TSI APU(Hrs)'][i] == '':
                        matches_tsi_Hrs_apu_att = re.search(ts_hrs_apu_reg, trax['index_time'][i-1])
                        if matches_tsi_Hrs_apu_att:
                            trax['TSI APU(Hrs)'][i] = matches_tsi_Hrs_apu_att[0].strip()
                            trax['index_time'][i] = re.sub(matches_tsi_Hrs_apu_att[0], '', trax['index_time'][i]).strip()

    #Search for index---------------------------------------------------------------------------------------------
    index_reg = 'Days|Mos|Yrs|Hrs\(APU\)|Hrs|Ldg|Flt|Enc|\(APU\)|ACH'

    for i in trax.index:
        for column in trax.columns[trax.columns.get_loc('dates')+1:]:
            match_index = re.search(index_reg, trax[column][i]) 
            if trax['index_time'][i] == '' and match_index:
                trax['index_time'][i] = match_index[0].strip()
                trax[column][i] = trax[column][i].replace(match_index[0], '').strip()

    #Join all dates in each row together-------------------------------------------------------------------------
    trax['dates'] = trax.loc[:,trax.columns[trax.isin(['Mos', 'Yrs', 'Hrs', 'Ldg', 'RE (-)']).any()][0]:].apply(lambda row: '\n'.join(row.values.astype(str)), axis=1)

    #Log---------------------------------------------------------------------------------------------------------
    log_mos_reg = '^(Mos|Days|Yrs)?(?:\\n)*\d{2}\-\w{3}\-\d{4}'
    log_hrs_reg = '(?:\+)?[0-9]{1,3}(?:[,.][0-9]{1,3})?(?:[,.][0-9]{1,2})?(?:\%)?'
    log_ldg_reg = '(?:\+)?[0-9]{1,3}[,]?[0-9]{0,3}(?:\%)?'
    log_flt_reg = '(?:\+)?[0-9]{1,3}([,][0-9]{1,3})?(?:\%)?'
    log_hrs_apu_reg = '(?:\+)?[0-9]{1,3}(?:[,.][0-9]{1,3})?(?:[,.][0-9]{1,2})?(?:\%)?'

    lookbehind_date = '\d{1,2}\-\w{3}\-\d{2,4}'
    for i in (trax.index):
        if any(substring in trax['index_time'][i] for substring in ['Days', 'Mos', 'Yrs']):
            matches_log_Mos = re.search(log_mos_reg, trax['dates'][i])
            if matches_log_Mos:
                trax['Log Date'][i] = matches_log_Mos[0].replace("Mos", "").replace("Yrs", "").replace("Days", "").strip()
            
        #look for dates
        if any(substring in trax['index_time'][i] for substring in ['Days', 'Mos', 'Yrs']) and trax['Log Date'][i] == '' and trax['index_time'][i+1] == '':
            matches_log_Mos_next = re.search(log_mos_reg, trax['dates'][i+1])
            if matches_log_Mos_next:
                trax['Log Date'][i] = matches_log_Mos_next[0].replace("Mos", "").replace("Yrs", "").replace("Days", "").strip()
                
        if any(substring in trax['index_time'][i] for substring in ['Hrs', 'ACH']) and re.search(lookbehind_date, str(trax.loc[i-3:i-1,'Log Date'].values)):
            matches_log_Hrs = re.search(log_hrs_reg, trax['dates'][i])
            if matches_log_Hrs and '+' not in matches_log_Hrs[0] and '%' not in matches_log_Hrs[0]:
                trax['Log Hours'][i] = matches_log_Hrs[0].strip()
                trax['dates'][i] = re.sub(matches_log_Hrs.group(), '', trax['dates'][i], 1)

        if 'Ldg' in trax['index_time'][i] and re.search(lookbehind_date, str(trax.loc[i-3:i-1,'Log Date'].values)):
            matches_log_Ldg = re.search(log_ldg_reg, trax['dates'][i])
            if matches_log_Ldg and '+' not in matches_log_Ldg[0] and '%' not in matches_log_Ldg[0]:
                trax['Log Landings'][i] = matches_log_Ldg[0].strip()
                trax['dates'][i] = re.sub(matches_log_Ldg.group(), '' ,trax['dates'][i], 1)

        if any(substring in trax['index_time'][i] for substring in ['Flt', 'Enc']) and re.search(lookbehind_date, str(trax.loc[i-5:i-1,'Log Date'].values)):
            matches_log_Flt = re.search(log_flt_reg, trax['dates'][i])
            if matches_log_Flt and '+' not in matches_log_Flt[0] and '%' not in matches_log_Flt[0]:
                trax['Log Cycles'][i] = matches_log_Flt[0].strip()
                trax['dates'][i] = re.sub(matches_log_Flt.group(), '' ,trax['dates'][i], 1)

        if '(APU)' in trax['index_time'][i] and 'Hrs' in trax['index_time'][i-2]:
            matches_log_Hrs_apu = re.search(log_hrs_apu_reg, trax['dates'][i-1])
            if matches_log_Hrs_apu and '+' not in matches_log_Hrs_apu[0] and '%' not in matches_log_Hrs_apu[0]:
                trax['Log APU(Hrs)'][i] = matches_log_Hrs_apu[0].strip()
                trax['dates'][i-1] = re.sub(matches_log_Hrs_apu.group(), '' ,trax['dates'][i-1], 1)
                    

    for i in (trax.index):
        trax['dates'][i] = re.sub(log_mos_reg, '' ,trax['dates'][i])

    #Recurring Value----------------------------------------------------------------------------------------------------
    req_mos_reg = '((?<=\\n)|^)[0-9]{1,3}((?=\\n)|$)'
    req_hrs_reg = '(?:\+)?[0-9]{1,3}(?:[,.][0-9]{1,3})?(?:[,.][0-9]{1,2})?(?:\%)?'
    req_ldg_reg = '(?:\+)?[0-9]{1,3}(?:[,.][0-9]{1,3})?(?:[,.][0-9]{1,2})?(?:\%)?'
    req_cyc_reg = '(?:\+)?[0-9]{1,3}(?:[,.][0-9]{1,3})?(?:[,.][0-9]{1,2})?(?:\%)?'

    for i in (trax.index):
        if any(substring in trax['index_time'][i] for substring in ['Days', 'Mos', 'Yrs']):
            matches_cur_Mos = re.search(req_mos_reg, trax['dates'][i])
            if matches_cur_Mos:
                if trax['index_time'][i] == 'Yrs':
                    trax['Recurring Months'][i] = str(int(matches_cur_Mos[0].strip())*12)
                    trax['dates'][i] = re.sub(req_mos_reg, '' ,trax['dates'][i], 1).strip()
                else:
                    trax['Recurring Months'][i] = (matches_cur_Mos[0].strip())
                    trax['dates'][i] = re.sub(req_mos_reg, '' ,trax['dates'][i], 1).strip()
        
        if any(substring in trax['index_time'][i] for substring in ['Hrs', 'ACH']):
            matches_cur_Hrs = re.search(req_hrs_reg, trax['dates'][i])
            if matches_cur_Hrs and '+' not in matches_cur_Hrs[0] and '%' not in matches_cur_Hrs[0]:
                trax['Recurring Hours'][i] = matches_cur_Hrs[0].strip()
                trax['dates'][i] = re.sub(req_hrs_reg, '' ,trax['dates'][i], 1).strip()
        
        if 'Ldg' in trax['index_time'][i]:
            matches_cur_Ldg = re.search(req_ldg_reg, trax['dates'][i])
            if matches_cur_Ldg and '+' not in matches_cur_Ldg[0] and '%' not in matches_cur_Ldg[0]:
                trax['Recurring Landings'][i] = matches_cur_Ldg[0].strip()
                trax['dates'][i] = re.sub(req_ldg_reg, '' ,trax['dates'][i], 1).strip()
                
        if any(substring in trax['index_time'][i] for substring in ['Flt', 'Enc']):
            matches_cur_cyc = re.search(req_cyc_reg, trax['dates'][i])
            if matches_cur_cyc and '+' not in matches_cur_cyc[0] and '%' not in matches_cur_cyc[0]:
                trax['Recurring Cycles'][i] = matches_cur_cyc[0].strip()
                trax['dates'][i] = re.sub(req_cyc_reg, '' ,trax['dates'][i], 1).strip()
                
        if '(APU)' in trax['index_time'][i] and 'Hrs' in trax['index_time'][i-2]:
                matches_cur_Hrs_apu = re.search(req_hrs_reg, trax['dates'][i-1])
                if matches_cur_Hrs_apu and '+' not in matches_cur_Hrs_apu[0] and '%' not in matches_cur_Hrs_apu[0]:
                    trax['Recurring APU(Hrs)'][i] = matches_cur_Hrs_apu[0].strip()
                    trax['dates'][i-1] = re.sub(matches_cur_Hrs_apu.group(), '' ,trax['dates'][i-1])

    # Tolerance Value------------------------------------------------------------------------------
    tol_mos_reg = '(?<=\+)\d{1,2}(%)?[m,d]'
    tol_hrs_reg = '(?<=\+)\d{1,2}(,)?(?:\d{1,2})?(?:\%)?'
    tol_ldg_reg = '(?<=\+)\d{1,2}(,)?(?:\d{1,2})?(?:\%)?'
    tol_cyc_reg = '(?<=\+)\d{1,2}(,)?(?:\d{1,2})?(?:\%)?'

    for i in (trax.index):
        if any(substring in trax['index_time'][i] for substring in ['Days', 'Mos', 'Yrs']):
            matches_tol_Mos = re.search(tol_mos_reg, trax['dates'][i])
            if matches_tol_Mos:
                trax['Tolerance Months'][i] = matches_tol_Mos[0].strip()
                trax['dates'][i] = re.sub(tol_mos_reg, '' ,trax['dates'][i], 1).strip()

        if any(substring in trax['index_time'][i] for substring in ['Hrs', 'ACH']):
            matches_tol_Hrs = re.search(tol_hrs_reg, trax['dates'][i])
            if matches_tol_Hrs:
                trax['Tolerance Hours'][i] = matches_tol_Hrs[0].strip()
                trax['dates'][i] = re.sub(tol_hrs_reg, '' ,trax['dates'][i], 1).strip()

        if 'Ldg' in trax['index_time'][i]:
            matches_tol_ldg = re.search(tol_ldg_reg, trax['dates'][i])
            if matches_tol_ldg:
                trax['Tolerance Landings'][i] = matches_tol_ldg[0].strip()
                trax['dates'][i] = re.sub(tol_ldg_reg, '' ,trax['dates'][i], 1).strip()

        if any(substring in trax['index_time'][i] for substring in ['Flt', 'Enc']):
            matches_tol_flt = re.search(tol_cyc_reg, trax['dates'][i])
            if matches_tol_flt:
                trax['Tolerance Cycles'][i] = matches_tol_flt[0].strip()
                trax['dates'][i] = re.sub(tol_cyc_reg, '' ,trax['dates'][i], 1).strip()

        if '(APU)' in trax['index_time'][i] and 'Hrs' in trax['index_time'][i-2]:
                matches_tol_Hrs_apu = re.search(tol_hrs_reg, trax['dates'][i-1])
                if matches_tol_Hrs_apu:
                    trax['Tolerance APU(Hrs)'][i] = matches_tol_Hrs_apu[0].strip()
                    trax['dates'][i-1] = re.sub(matches_cur_Hrs_apu.group(), '' ,trax['dates'][i-1])

    #Convert date to MM/DD/YYYY-----------------------------------------------------------------------
    date_reg = '(?<=(\-))([\w]){3}(?=(\-))'
    for i in (trax.index):
        if trax['Log Date'][i] != '':
            match_date = re.search(date_reg, trax['Log Date'][i])
            if match_date:
                trax['Log Date'][i] = re.sub('(?<=(\-))([\w]){3}(?=(\-))', str(list(calendar.month_abbr).index(match_date[0])) ,trax['Log Date'][i])
                trax['Log Date'][i] = re.sub('[\-]', '/' ,trax['Log Date'][i])
                trax['Log Date'][i] = pd.to_datetime(str(trax['Log Date'][i]), format='%d/%m/%Y', dayfirst=True).strftime('%m/%d/%Y')

    #Drop Headers----------------------------------------------------------------------------------
    for i in trax.index:
        if trax['Regular Notes'][i] == ' TSNI SEQ PN/SN MOC NOTE OR COMPONENT CONDITION':
            trax['Regular Notes'][i] = ''
        if trax['Regular Notes'][i] == ' SEQ':
            trax['Regular Notes'][i] = ''
        if trax['Regular Notes'][i] == ' SEQ PN/SN MOC NOTE OR COMPONENT CONDITION':
            trax['Regular Notes'][i] = ''
        if trax['Regular Notes'][i] == ' OWNER/OPERATOR: JET LINX AVIATION, LLC SEQ':
            trax['Regular Notes'][i] = ''
        if trax['Regular Notes'][i] == ' OWNER/OPERATOR: JET LINX AVIATION, LLC MOC NOTE OR COMPONENT CONDITION SEQ PN/SN TSNI':
            trax['Regular Notes'][i] = ''
    #Assign NaN to all null values--------------------------------------------------------------------------
    trax = trax.replace('', np.nan)
    trax = trax.replace('nan', np.nan)
    trax = trax.replace('nan\n', np.nan) 

    #tracked by for ACH------------------------------------------------------------------------------------
    for i in trax.index:
        if 'ACH' in str(trax['index_time'][i]):
            trax['Tracked By'][trax.loc[:i, 'Tracked By'].dropna().index[-1]] = 'Air Conditioner'

    #Extend id numbers -----------------------------------------------------------------------------------
    trax['id'] = trax['id'].fillna(method='ffill')

    #Move values to the correct position------------------------------------------------------------------
    trax['ATA Code']= trax['ATA Code'].groupby(trax['id']).bfill().fillna('')

    trax['Regular Notes']= trax['Regular Notes'].groupby(trax['id']).bfill().fillna('')

    trax['Tracked By'] = trax['Tracked By'].groupby(trax['id']).bfill().fillna('')

    trax['Position'] = trax['Position'].groupby(trax['id']).bfill().fillna('')

    trax['Part Number'] = trax['Part Number'].groupby(trax['id']).bfill().fillna('')
    trax['Serial Number'] = trax['Serial Number'].groupby(trax['id']).bfill().fillna('')

    trax['Interval'] = trax['Interval'].groupby(trax['id']).bfill().fillna('')
    trax['Reference'] = trax['Reference'].groupby(trax['id']).bfill().fillna('')

    trax['Log Date'] = trax['Log Date'].groupby(trax['id']).bfill().fillna('')
    trax['Log Hours'] = trax['Log Hours'].groupby(trax['id']).bfill().fillna('')
    trax['Log Landings'] = trax['Log Landings'].groupby(trax['id']).bfill().fillna('')
    trax['Log Cycles'] = trax['Log Cycles'].groupby(trax['id']).bfill().fillna('')
    trax['Log APU(Hrs)'] = trax['Log APU(Hrs)'].groupby(trax['id']).bfill().fillna('')

    trax['Recurring Months'] = trax['Recurring Months'].groupby(trax['id']).bfill().fillna('')
    trax['Recurring Hours'] = trax['Recurring Hours'].groupby(trax['id']).bfill().fillna('')
    trax['Recurring Landings'] = trax['Recurring Landings'].groupby(trax['id']).bfill().fillna('')
    trax['Recurring Cycles'] = trax['Recurring Cycles'].groupby(trax['id']).bfill().fillna('')
    trax['Recurring APU(Hrs)'] = trax['Recurring APU(Hrs)'].groupby(trax['id']).bfill().fillna('')

    trax['Tolerance Months'] = trax['Tolerance Months'].groupby(trax['id']).bfill().fillna('')
    trax['Tolerance Hours'] = trax['Tolerance Hours'].groupby(trax['id']).bfill().fillna('')
    trax['Tolerance Landings'] = trax['Tolerance Landings'].groupby(trax['id']).bfill().fillna('')
    trax['Tolerance Cycles'] = trax['Tolerance Cycles'].groupby(trax['id']).bfill().fillna('')
    trax['Tolerance APU(Hrs)'] = trax['Tolerance APU(Hrs)'].groupby(trax['id']).bfill().fillna('')

    trax['TSNI Hours'] = trax['TSNI Hours'].groupby(trax['id']).bfill().fillna('')
    trax['TSNI Landings'] = trax['TSNI Landings'].groupby(trax['id']).bfill().fillna('')
    trax['TSNI Cycles'] = trax['TSNI Cycles'].groupby(trax['id']).bfill().fillna('')
    trax['TSNI APU(Hrs)'] = trax['TSNI APU(Hrs)'].groupby(trax['id']).bfill().fillna('')

    trax['TSOI Hours'] = trax['TSOI Hours'].groupby(trax['id']).bfill().fillna('')
    trax['TSOI Landings'] = trax['TSOI Landings'].groupby(trax['id']).bfill().fillna('')
    trax['TSOI Cycles'] = trax['TSOI Cycles'].groupby(trax['id']).bfill().fillna('')
    trax['TSOI APU(Hrs)'] = trax['TSOI APU(Hrs)'].groupby(trax['id']).bfill().fillna('')

    trax['TSRI Hours'] = trax['TSRI Hours'].groupby(trax['id']).bfill().fillna('')
    trax['TSRI Landings'] = trax['TSRI Landings'].groupby(trax['id']).bfill().fillna('')
    trax['TSRI Cycles'] = trax['TSRI Cycles'].groupby(trax['id']).bfill().fillna('')
    trax['TSRI APU(Hrs)'] = trax['TSRI APU(Hrs)'].groupby(trax['id']).bfill().fillna('')

    trax['TSI Hours'] = trax['TSI Hours'].groupby(trax['id']).bfill().fillna('')
    trax['TSI Landings'] = trax['TSI Landings'].groupby(trax['id']).bfill().fillna('')
    trax['TSI Cycles'] = trax['TSI Cycles'].groupby(trax['id']).bfill().fillna('')
    trax['TSI APU(Hrs)'] = trax['TSI APU(Hrs)'].groupby(trax['id']).bfill().fillna('')
    #Drop redundant rows-----------------------------------------------------------------------------------
    # trax = trax.dropna(subset = ['Item'])
    trax = trax.dropna(subset = ['Description'])
    trax.reset_index(drop=True, inplace =True)

    #Renaming the columns----------------------------------------------------------------------------------
    trax = trax.rename(columns={'Item':'Manufacturing Maintenance Code',           
                                'Interval': 'Interval Adjustment',
                                'TSNI Hours': 'Time Since New Hour',
                                'TSNI Landings' : 'Time Since New Landings',
                                'TSNI Cycles' : 'Time Since New Cycles',
                                'TSNI APU(Hrs)' : 'Time Since New APU(Hrs)',
                                'TSOI Hours' : 'Time Since Overhaul Hours',
                                'TSOI Landings' : 'Time Since Overhaul Landings',
                                'TSOI Cycles' : 'Time Since Overhaul Cycles',
                                'TSOI APU(Hrs)' : 'Time Since Overhaul APU(Hrs)',
                                'TSRI Hours' : 'Time Since Repair Hours',
                                'TSRI Landings' : 'Time Since Repair Landings',
                                'TSRI Cycles' : 'Time Since Repair Cycles',
                                'TSRI APU(Hrs)' : 'Time Since Repair APU(Hrs)',
                                'TSI Hours' : 'Time Since Install Hours',
                                'TSI Landings' : 'Time Since Install Landings',
                                'TSI Cycles' : 'Time Since Install Cycles',
                                'TSI APU(Hrs)' : 'Time Since Install APU(Hrs)'
                            })

    trax = trax.dropna(subset = ['id'])
    #Remove Redundant Columns--------------------------------------------------------------------------
    trax.drop(['Item Code', 'id', 'CW', 'TSNI', 'TSOI', 'TSRI', 'TSI', 'index_time', 'dates','CW+REQ+TOL'], axis=1, inplace=True, errors='ignore')
    # trax.drop(trax.columns[25:], axis=1, inplace=True)
    trax.reset_index(drop=True, inplace =True)
    trax = trax.replace('nan', np.nan)
    trax = trax.replace('', np.nan)
    #set the column orders-----------------------------------------------------------------------------
    new_order = ['ATA Code', 'Manufacturing Maintenance Code', 'Description', 'Part Number', 'Serial Number', 
                    'Tracked By', 'Position', 'Log Date', 'Log Hours', 'Log Landings', 'Log Cycles', 'Log APU(Hrs)', 
                    'Recurring Hours', 'Recurring Months', 'Recurring Landings', 'Recurring Cycles', 'Recurring APU(Hrs)', 
                    'Regular Notes', 'Interval Adjustment', 'Reference', 'Tolerance Hours', 'Tolerance Months', 
                    'Tolerance Landings', 'Tolerance Cycles', 'Tolerance APU(Hrs)', 'Time Since New Hour', 'Time Since New Landings',
                    'Time Since New Cycles', 'Time Since New APU(Hrs)', 'Time Since Overhaul Hours', 'Time Since Overhaul Landings',
                    'Time Since Overhaul Cycles', 'Time Since Overhaul APU(Hrs)', 'Time Since Repair Hours', 'Time Since Repair Landings',
                    'Time Since Repair Cycles', 'Time Since Repair APU(Hrs)', 'Time Since Install Hours', 'Time Since Install Landings', 
                    'Time Since Install Cycles', 'Time Since Install APU(Hrs)']
    trax = trax.reindex(columns=new_order)

    #Moving Rec Cyc to Ldng----------------------------------------------------------------------------
    for i in (trax.index):
        if trax['Recurring Cycles'][i] != '':
            if 'Airframe' in trax['Tracked By'][i] and trax['Log Landings'][i] == trax['Log Cycles'][i]:
                trax['Recurring Landings'][i] = trax['Recurring Cycles'][i]
                trax['Recurring Cycles'][i] = ''

    return trax