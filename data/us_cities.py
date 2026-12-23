#!/usr/bin/env python3
"""
美国300个主要城市数据
"""

US_CITIES_300 = [
    # 纽约州
    {"name": "New York", "state": "NY", "population": 8336817},
    {"name": "Buffalo", "state": "NY", "population": 278349},
    {"name": "Rochester", "state": "NY", "population": 211328},
    {"name": "Yonkers", "state": "NY", "population": 199663},
    {"name": "Syracuse", "state": "NY", "population": 142749},
    {"name": "Albany", "state": "NY", "population": 97856},
    
    # 加利福尼亚州
    {"name": "Los Angeles", "state": "CA", "population": 3979576},
    {"name": "San Diego", "state": "CA", "population": 1423851},
    {"name": "San Jose", "state": "CA", "population": 1021795},
    {"name": "San Francisco", "state": "CA", "population": 881549},
    {"name": "Fresno", "state": "CA", "population": 542107},
    {"name": "Sacramento", "state": "CA", "population": 513624},
    {"name": "Long Beach", "state": "CA", "population": 462257},
    {"name": "Oakland", "state": "CA", "population": 433031},
    {"name": "Bakersfield", "state": "CA", "population": 403455},
    {"name": "Anaheim", "state": "CA", "population": 350742},
    {"name": "Santa Ana", "state": "CA", "population": 332318},
    {"name": "Riverside", "state": "CA", "population": 330063},
    {"name": "Stockton", "state": "CA", "population": 322120},
    {"name": "Irvine", "state": "CA", "population": 287401},
    {"name": "Chula Vista", "state": "CA", "population": 274165},
    {"name": "Fremont", "state": "CA", "population": 240214},
    {"name": "San Bernardino", "state": "CA", "population": 222101},
    {"name": "Modesto", "state": "CA", "population": 218464},
    {"name": "Oxnard", "state": "CA", "population": 207906},
    {"name": "Fontana", "state": "CA", "population": 212704},
    {"name": "Moreno Valley", "state": "CA", "population": 212786},
    {"name": "Huntington Beach", "state": "CA", "population": 199223},
    {"name": "Glendale", "state": "CA", "population": 199303},
    {"name": "Santa Clarita", "state": "CA", "population": 210089},
    {"name": "Garden Grove", "state": "CA", "population": 171788},
    {"name": "Oceanside", "state": "CA", "population": 175462},
    {"name": "Rancho Cucamonga", "state": "CA", "population": 177752},
    {"name": "Ontario", "state": "CA", "population": 181107},
    {"name": "Santa Rosa", "state": "CA", "population": 176930},
    {"name": "Elk Grove", "state": "CA", "population": 177123},
    {"name": "Corona", "state": "CA", "population": 169631},
    {"name": "Lancaster", "state": "CA", "population": 157153},
    {"name": "Palmdale", "state": "CA", "population": 155078},
    {"name": "Salinas", "state": "CA", "population": 155340},
    {"name": "Pasadena", "state": "CA", "population": 141371},
    {"name": "Hayward", "state": "CA", "population": 162957},
    {"name": "Pomona", "state": "CA", "population": 151348},
    {"name": "Torrance", "state": "CA", "population": 143518},
    {"name": "Escondido", "state": "CA", "population": 151425},
    {"name": "Sunnyvale", "state": "CA", "population": 152703},
    {"name": "Orange", "state": "CA", "population": 139484},
    {"name": "Fullerton", "state": "CA", "population": 141868},
    {"name": "Thousand Oaks", "state": "CA", "population": 126812},
    {"name": "Visalia", "state": "CA", "population": 135803},
    {"name": "Simi Valley", "state": "CA", "population": 125775},
    {"name": "Concord", "state": "CA", "population": 125808},
    {"name": "Roseville", "state": "CA", "population": 141491},
    {"name": "Victorville", "state": "CA", "population": 134810},
    
    # 伊利诺伊州
    {"name": "Chicago", "state": "IL", "population": 2693976},
    {"name": "Aurora", "state": "IL", "population": 197899},
    {"name": "Naperville", "state": "IL", "population": 148449},
    {"name": "Joliet", "state": "IL", "population": 150362},
    {"name": "Rockford", "state": "IL", "population": 145609},
    {"name": "Elgin", "state": "IL", "population": 110849},
    {"name": "Springfield", "state": "IL", "population": 114396},
    {"name": "Peoria", "state": "IL", "population": 113150},
    {"name": "Champaign", "state": "IL", "population": 88909},
    
    # 德克萨斯州
    {"name": "Houston", "state": "TX", "population": 2320268},
    {"name": "San Antonio", "state": "TX", "population": 1547253},
    {"name": "Dallas", "state": "TX", "population": 1343573},
    {"name": "Austin", "state": "TX", "population": 978908},
    {"name": "Fort Worth", "state": "TX", "population": 909585},
    {"name": "El Paso", "state": "TX", "population": 681728},
    {"name": "Arlington", "state": "TX", "population": 398854},
    {"name": "Corpus Christi", "state": "TX", "population": 326586},
    {"name": "Plano", "state": "TX", "population": 287677},
    {"name": "Lubbock", "state": "TX", "population": 258862},
    {"name": "Garland", "state": "TX", "population": 239928},
    {"name": "Irving", "state": "TX", "population": 239289},
    {"name": "Frisco", "state": "TX", "population": 209980},
    {"name": "McKinney", "state": "TX", "population": 199177},
    {"name": "Amarillo", "state": "TX", "population": 199371},
    {"name": "Brownsville", "state": "TX", "population": 183299},
    {"name": "Pasadena", "state": "TX", "population": 151950},
    {"name": "Mesquite", "state": "TX", "population": 140694},
    {"name": "Killeen", "state": "TX", "population": 153830},
    {"name": "McAllen", "state": "TX", "population": 142210},
    {"name": "Midland", "state": "TX", "population": 142360},
    {"name": "Beaumont", "state": "TX", "population": 112920},
    {"name": "Round Rock", "state": "TX", "population": 133372},
    {"name": "Carrollton", "state": "TX", "population": 135984},
    {"name": "Waco", "state": "TX", "population": 138183},
    {"name": "Abilene", "state": "TX", "population": 125182},
    {"name": "Denton", "state": "TX", "population": 141641},
    {"name": "Odessa", "state": "TX", "population": 123339},
    {"name": "Wichita Falls", "state": "TX", "population": 104689},
    {"name": "Richardson", "state": "TX", "population": 121323},
    {"name": "Lewisville", "state": "TX", "population": 111748},
    {"name": "Tyler", "state": "TX", "population": 106186},
    {"name": "Pearland", "state": "TX", "population": 122629},
    {"name": "College Station", "state": "TX", "population": 120511},
    {"name": "San Angelo", "state": "TX", "population": 101014},
    {"name": "Allen", "state": "TX", "population": 105623},
    {"name": "Laredo", "state": "TX", "population": 263193},
    
    # 亚利桑那州
    {"name": "Phoenix", "state": "AZ", "population": 1680992},
    {"name": "Tucson", "state": "AZ", "population": 548073},
    {"name": "Mesa", "state": "AZ", "population": 518012},
    {"name": "Chandler", "state": "AZ", "population": 261165},
    {"name": "Scottsdale", "state": "AZ", "population": 255310},
    {"name": "Glendale", "state": "AZ", "population": 252381},
    {"name": "Gilbert", "state": "AZ", "population": 258278},
    {"name": "Tempe", "state": "AZ", "population": 192364},
    {"name": "Peoria", "state": "AZ", "population": 175798},
    {"name": "Surprise", "state": "AZ", "population": 143148},
    {"name": "Yuma", "state": "AZ", "population": 100858},
    {"name": "Avondale", "state": "AZ", "population": 87955},
    {"name": "Goodyear", "state": "AZ", "population": 87539},
    {"name": "Flagstaff", "state": "AZ", "population": 75587},
    
    # 宾夕法尼亚州
    {"name": "Philadelphia", "state": "PA", "population": 1584064},
    {"name": "Pittsburgh", "state": "PA", "population": 300286},
    {"name": "Allentown", "state": "PA", "population": 121283},
    {"name": "Erie", "state": "PA", "population": 94831},
    {"name": "Reading", "state": "PA", "population": 88413},
    {"name": "Scranton", "state": "PA", "population": 77182},
    {"name": "Bethlehem", "state": "PA", "population": 75781},
    
    # 佛罗里达州
    {"name": "Jacksonville", "state": "FL", "population": 911507},
    {"name": "Miami", "state": "FL", "population": 467963},
    {"name": "Tampa", "state": "FL", "population": 399700},
    {"name": "Orlando", "state": "FL", "population": 287442},
    {"name": "St. Petersburg", "state": "FL", "population": 261088},
    {"name": "Hialeah", "state": "FL", "population": 238942},
    {"name": "Tallahassee", "state": "FL", "population": 194500},
    {"name": "Fort Lauderdale", "state": "FL", "population": 182434},
    {"name": "Port St. Lucie", "state": "FL", "population": 204885},
    {"name": "Cape Coral", "state": "FL", "population": 194016},
    {"name": "Pembroke Pines", "state": "FL", "population": 171816},
    {"name": "Hollywood", "state": "FL", "population": 153651},
    {"name": "Gainesville", "state": "FL", "population": 141085},
    {"name": "Miramar", "state": "FL", "population": 140828},
    {"name": "Coral Springs", "state": "FL", "population": 133759},
    {"name": "Clearwater", "state": "FL", "population": 116946},
    {"name": "Palm Bay", "state": "FL", "population": 114187},
    {"name": "Lakeland", "state": "FL", "population": 112136},
    {"name": "West Palm Beach", "state": "FL", "population": 111398},
    {"name": "Pompano Beach", "state": "FL", "population": 112118},
    {"name": "Davie", "state": "FL", "population": 105609},
    {"name": "Miami Gardens", "state": "FL", "population": 113181},
    {"name": "Sunrise", "state": "FL", "population": 94445},
    {"name": "Plantation", "state": "FL", "population": 94644},
    {"name": "Boca Raton", "state": "FL", "population": 99247},
    {"name": "Kissimmee", "state": "FL", "population": 71475},
    {"name": "Deltona", "state": "FL", "population": 92473},
    
    # 俄亥俄州
    {"name": "Columbus", "state": "OH", "population": 898553},
    {"name": "Cleveland", "state": "OH", "population": 381009},
    {"name": "Cincinnati", "state": "OH", "population": 303940},
    {"name": "Toledo", "state": "OH", "population": 272779},
    {"name": "Akron", "state": "OH", "population": 197597},
    {"name": "Dayton", "state": "OH", "population": 140640},
    {"name": "Parma", "state": "OH", "population": 79527},
    {"name": "Canton", "state": "OH", "population": 70447},
    {"name": "Youngstown", "state": "OH", "population": 64785},
    
    # 佐治亚州
    {"name": "Atlanta", "state": "GA", "population": 506811},
    {"name": "Augusta", "state": "GA", "population": 202195},
    {"name": "Columbus", "state": "GA", "population": 195769},
    {"name": "Savannah", "state": "GA", "population": 146764},
    {"name": "Athens", "state": "GA", "population": 127315},
    {"name": "Sandy Springs", "state": "GA", "population": 109452},
    {"name": "Macon", "state": "GA", "population": 91901},
    {"name": "Roswell", "state": "GA", "population": 92753},
    {"name": "Albany", "state": "GA", "population": 72539},
    {"name": "Johns Creek", "state": "GA", "population": 83896},
    
    # 密歇根州
    {"name": "Detroit", "state": "MI", "population": 670031},
    {"name": "Grand Rapids", "state": "MI", "population": 200217},
    {"name": "Warren", "state": "MI", "population": 134141},
    {"name": "Sterling Heights", "state": "MI", "population": 132019},
    {"name": "Ann Arbor", "state": "MI", "population": 121890},
    {"name": "Lansing", "state": "MI", "population": 119128},
    {"name": "Flint", "state": "MI", "population": 95938},
    {"name": "Dearborn", "state": "MI", "population": 93932},
    {"name": "Livonia", "state": "MI", "population": 93835},
    
    # 北卡罗来纳州
    {"name": "Charlotte", "state": "NC", "population": 885708},
    {"name": "Raleigh", "state": "NC", "population": 474069},
    {"name": "Greensboro", "state": "NC", "population": 296710},
    {"name": "Durham", "state": "NC", "population": 278993},
    {"name": "Winston-Salem", "state": "NC", "population": 247945},
    {"name": "Fayetteville", "state": "NC", "population": 209468},
    {"name": "Cary", "state": "NC", "population": 170282},
    {"name": "Wilmington", "state": "NC", "population": 123744},
    {"name": "High Point", "state": "NC", "population": 112791},
    
    # 弗吉尼亚州
    {"name": "Virginia Beach", "state": "VA", "population": 459470},
    {"name": "Norfolk", "state": "VA", "population": 244076},
    {"name": "Chesapeake", "state": "VA", "population": 244835},
    {"name": "Richmond", "state": "VA", "population": 230436},
    {"name": "Newport News", "state": "VA", "population": 179626},
    {"name": "Alexandria", "state": "VA", "population": 159200},
    {"name": "Hampton", "state": "VA", "population": 134510},
    {"name": "Roanoke", "state": "VA", "population": 99043},
    
    # 华盛顿州
    {"name": "Seattle", "state": "WA", "population": 753675},
    {"name": "Spokane", "state": "WA", "population": 222981},
    {"name": "Tacoma", "state": "WA", "population": 217827},
    {"name": "Vancouver", "state": "WA", "population": 184009},
    {"name": "Bellevue", "state": "WA", "population": 148164},
    {"name": "Kent", "state": "WA", "population": 132319},
    {"name": "Everett", "state": "WA", "population": 111907},
    {"name": "Renton", "state": "WA", "population": 101593},
    {"name": "Yakima", "state": "WA", "population": 93764},
    
    # 马萨诸塞州
    {"name": "Boston", "state": "MA", "population": 692600},
    {"name": "Worcester", "state": "MA", "population": 185428},
    {"name": "Springfield", "state": "MA", "population": 153606},
    {"name": "Cambridge", "state": "MA", "population": 118927},
    {"name": "Lowell", "state": "MA", "population": 111176},
    {"name": "Brockton", "state": "MA", "population": 95708},
    {"name": "New Bedford", "state": "MA", "population": 95315},
    
    # 印第安纳州
    {"name": "Indianapolis", "state": "IN", "population": 876384},
    {"name": "Fort Wayne", "state": "IN", "population": 270402},
    {"name": "Evansville", "state": "IN", "population": 118252},
    {"name": "South Bend", "state": "IN", "population": 102245},
    {"name": "Carmel", "state": "IN", "population": 101064},
    {"name": "Fishers", "state": "IN", "population": 95310},
    
    # 科罗拉多州
    {"name": "Denver", "state": "CO", "population": 727211},
    {"name": "Colorado Springs", "state": "CO", "population": 478961},
    {"name": "Aurora", "state": "CO", "population": 379289},
    {"name": "Fort Collins", "state": "CO", "population": 170246},
    {"name": "Lakewood", "state": "CO", "population": 157871},
    {"name": "Thornton", "state": "CO", "population": 141467},
    {"name": "Arvada", "state": "CO", "population": 121272},
    {"name": "Westminster", "state": "CO", "population": 113575},
    {"name": "Pueblo", "state": "CO", "population": 112361},
    {"name": "Centennial", "state": "CO", "population": 110931},
    {"name": "Boulder", "state": "CO", "population": 105673},
    
    # 明尼苏达州
    {"name": "Minneapolis", "state": "MN", "population": 429606},
    {"name": "Saint Paul", "state": "MN", "population": 308096},
    {"name": "Rochester", "state": "MN", "population": 118160},
    {"name": "Duluth", "state": "MN", "population": 86021},
    {"name": "Bloomington", "state": "MN", "population": 84943},
    {"name": "Brooklyn Park", "state": "MN", "population": 80169},
    
    # 内华达州
    {"name": "Las Vegas", "state": "NV", "population": 651319},
    {"name": "Henderson", "state": "NV", "population": 310390},
    {"name": "Reno", "state": "NV", "population": 255601},
    {"name": "North Las Vegas", "state": "NV", "population": 251974},
    {"name": "Sparks", "state": "NV", "population": 110089},
    {"name": "Carson City", "state": "NV", "population": 55414},
    
    # 俄勒冈州
    {"name": "Portland", "state": "OR", "population": 654741},
    {"name": "Salem", "state": "OR", "population": 174365},
    {"name": "Eugene", "state": "OR", "population": 172622},
    {"name": "Gresham", "state": "OR", "population": 111933},
    {"name": "Hillsboro", "state": "OR", "population": 106543},
    {"name": "Beaverton", "state": "OR", "population": 98216},
    
    # 犹他州
    {"name": "Salt Lake City", "state": "UT", "population": 200567},
    {"name": "West Valley City", "state": "UT", "population": 135736},
    {"name": "Provo", "state": "UT", "population": 116199},
    {"name": "West Jordan", "state": "UT", "population": 116045},
    {"name": "Orem", "state": "UT", "population": 97699},
    {"name": "Sandy", "state": "UT", "population": 95562},
    {"name": "Ogden", "state": "UT", "population": 88453},
    
    # 堪萨斯州
    {"name": "Wichita", "state": "KS", "population": 389938},
    {"name": "Overland Park", "state": "KS", "population": 195494},
    {"name": "Kansas City", "state": "KS", "population": 153014},
    {"name": "Olathe", "state": "KS", "population": 140545},
    {"name": "Topeka", "state": "KS", "population": 125904},
    
    # 密苏里州
    {"name": "Kansas City", "state": "MO", "population": 495327},
    {"name": "Saint Louis", "state": "MO", "population": 300576},
    {"name": "Springfield", "state": "MO", "population": 169176},
    {"name": "Independence", "state": "MO", "population": 117073},
    {"name": "Columbia", "state": "MO", "population": 124769},
    {"name": "Lee's Summit", "state": "MO", "population": 101077},
    
    # 威斯康星州
    {"name": "Milwaukee", "state": "WI", "population": 590157},
    {"name": "Madison", "state": "WI", "population": 269840},
    {"name": "Green Bay", "state": "WI", "population": 104879},
    {"name": "Kenosha", "state": "WI", "population": 100164},
    {"name": "Racine", "state": "WI", "population": 77008},
    
    # 田纳西州
    {"name": "Nashville", "state": "TN", "population": 670820},
    {"name": "Memphis", "state": "TN", "population": 651073},
    {"name": "Knoxville", "state": "TN", "population": 187603},
    {"name": "Chattanooga", "state": "TN", "population": 182799},
    {"name": "Clarksville", "state": "TN", "population": 158146},
    {"name": "Murfreesboro", "state": "TN", "population": 152769},
    
    # 马里兰州
    {"name": "Baltimore", "state": "MD", "population": 593490},
    {"name": "Frederick", "state": "MD", "population": 72106},
    {"name": "Rockville", "state": "MD", "population": 67819},
    {"name": "Gaithersburg", "state": "MD", "population": 67894},
    {"name": "Bowie", "state": "MD", "population": 58368},
    
    # 俄克拉荷马州
    {"name": "Oklahoma City", "state": "OK", "population": 655057},
    {"name": "Tulsa", "state": "OK", "population": 401190},
    {"name": "Norman", "state": "OK", "population": 124086},
    {"name": "Broken Arrow", "state": "OK", "population": 111547},
    {"name": "Edmond", "state": "OK", "population": 94734},
    
    # 肯塔基州
    {"name": "Louisville", "state": "KY", "population": 617638},
    {"name": "Lexington", "state": "KY", "population": 323152},
    {"name": "Bowling Green", "state": "KY", "population": 71388},
    {"name": "Owensboro", "state": "KY", "population": 60131},
    
    # 新泽西州
    {"name": "Newark", "state": "NJ", "population": 282090},
    {"name": "Jersey City", "state": "NJ", "population": 262075},
    {"name": "Paterson", "state": "NJ", "population": 145233},
    {"name": "Elizabeth", "state": "NJ", "population": 128512},
    {"name": "Edison", "state": "NJ", "population": 100447},
    {"name": "Woodbridge", "state": "NJ", "population": 100450},
    
    # 康涅狄格州
    {"name": "Bridgeport", "state": "CT", "population": 144223},
    {"name": "New Haven", "state": "CT", "population": 130331},
    {"name": "Stamford", "state": "CT", "population": 129638},
    {"name": "Hartford", "state": "CT", "population": 120577},
    {"name": "Waterbury", "state": "CT", "population": 107402},
    
    # 新墨西哥州
    {"name": "Albuquerque", "state": "NM", "population": 560513},
    {"name": "Las Cruces", "state": "NM", "population": 103395},
    {"name": "Santa Fe", "state": "NM", "population": 84833},
    
    # 内布拉斯加州
    {"name": "Omaha", "state": "NE", "population": 478192},
    {"name": "Lincoln", "state": "NE", "population": 289102},
    {"name": "Bellevue", "state": "NE", "population": 64062},
    
    # 爱荷华州
    {"name": "Des Moines", "state": "IA", "population": 214237},
    {"name": "Cedar Rapids", "state": "IA", "population": 133562},
    {"name": "Davenport", "state": "IA", "population": 101585},
    {"name": "Sioux City", "state": "IA", "population": 82684},
    
    # 阿拉巴马州
    {"name": "Huntsville", "state": "AL", "population": 200574},
    {"name": "Birmingham", "state": "AL", "population": 200733},
    {"name": "Montgomery", "state": "AL", "population": 198218},
    {"name": "Mobile", "state": "AL", "population": 188720},
    {"name": "Tuscaloosa", "state": "AL", "population": 101129},
    
    # 路易斯安那州
    {"name": "New Orleans", "state": "LA", "population": 390144},
    {"name": "Baton Rouge", "state": "LA", "population": 220236},
    {"name": "Shreveport", "state": "LA", "population": 181211},
    {"name": "Lafayette", "state": "LA", "population": 126143},
    {"name": "Lake Charles", "state": "LA", "population": 78834},
    
    # 南卡罗来纳州
    {"name": "Charleston", "state": "SC", "population": 150277},
    {"name": "Columbia", "state": "SC", "population": 136632},
    {"name": "North Charleston", "state": "SC", "population": 115682},
    {"name": "Mount Pleasant", "state": "SC", "population": 91781},
    {"name": "Greenville", "state": "SC", "population": 70535},
    
    # 密西西比州
    {"name": "Jackson", "state": "MS", "population": 153701},
    {"name": "Gulfport", "state": "MS", "population": 71750},
    {"name": "Biloxi", "state": "MS", "population": 45968},
    
    # 阿肯色州
    {"name": "Little Rock", "state": "AR", "population": 197312},
    {"name": "Fort Smith", "state": "AR", "population": 87893},
    {"name": "Fayetteville", "state": "AR", "population": 87480},
    
    # 爱达荷州
    {"name": "Boise", "state": "ID", "population": 235684},
    {"name": "Meridian", "state": "ID", "population": 114378},
    {"name": "Nampa", "state": "ID", "population": 100200},
    
    # 新罕布什尔州
    {"name": "Manchester", "state": "NH", "population": 115478},
    {"name": "Nashua", "state": "NH", "population": 89355},
    
    # 缅因州
    {"name": "Portland", "state": "ME", "population": 66502},
    
    # 罗德岛州
    {"name": "Providence", "state": "RI", "population": 179883},
    
    # 佛蒙特州
    {"name": "Burlington", "state": "VT", "population": 42777},
    
    # 特拉华州
    {"name": "Wilmington", "state": "DE", "population": 70251},
    {"name": "Dover", "state": "DE", "population": 38110},
    
    # 夏威夷州
    {"name": "Honolulu", "state": "HI", "population": 350964},
    {"name": "Pearl City", "state": "HI", "population": 45670},
    
    # 阿拉斯加州
    {"name": "Anchorage", "state": "AK", "population": 288000},
    {"name": "Fairbanks", "state": "AK", "population": 31500},
    
    # 蒙大拿州
    {"name": "Billings", "state": "MT", "population": 109577},
    {"name": "Missoula", "state": "MT", "population": 74068},
    
    # 北达科他州
    {"name": "Fargo", "state": "ND", "population": 124844},
    {"name": "Bismarck", "state": "ND", "population": 73529},
    
    # 南达科他州
    {"name": "Sioux Falls", "state": "SD", "population": 181883},
    {"name": "Rapid City", "state": "SD", "population": 75044},
    
    # 怀俄明州
    {"name": "Cheyenne", "state": "WY", "population": 64589},
    {"name": "Casper", "state": "WY", "population": 57513},
    
    # 西弗吉尼亚州
    {"name": "Charleston", "state": "WV", "population": 46536},
    {"name": "Huntington", "state": "WV", "population": 45100},
]


def get_all_cities():
    """获取所有城市列表"""
    return US_CITIES_300


def get_cities_by_state(state):
    """根据州获取城市列表"""
    return [city for city in US_CITIES_300 if city['state'] == state]


def get_city_count():
    """获取城市总数"""
    return len(US_CITIES_300)


if __name__ == "__main__":
    print(f"美国城市总数: {get_city_count()}")
    print(f"\n各州城市分布:")
    
    state_counts = {}
    for city in US_CITIES_300:
        state = city['state']
        if state not in state_counts:
            state_counts[state] = 0
        state_counts[state] += 1
    
    for state, count in sorted(state_counts.items()):
        print(f"  {state}: {count} 个城市")
