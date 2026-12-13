# GS subjects merged: each chapter covers Prelims facts + Mains analysis
GS = "Prelims + Mains (GS)"

def add(S):
 S["05-History"] = ("History (Ancient, Medieval, Modern, Freedom Struggle, World)", GS, [
  ("Ancient India", [
   ("01-sources-prehistory", "Sources, prehistory, Stone Age, Chalcolithic"),
   ("02-indus-valley", "Indus Valley Civilisation"),
   ("03-vedic-later-vedic", "Vedic and Later Vedic age"),
   ("04-jainism-buddhism", "Jainism, Buddhism, 6th-century BCE religious movements"),
   ("05-mahajanapadas-mauryas", "Mahajanapadas, Magadha, Mauryan Empire"),
   ("06-post-mauryan-sangam", "Post-Mauryan dynasties, Sangam age"),
   ("07-guptas-harsha", "Gupta age, Harsha, post-Gupta"),
   ("08-south-india-pallavas-cholas", "Pallavas, Chalukyas, Rashtrakutas, Cholas"),
  ]),
  ("Medieval India", [
   ("09-early-medieval-rajputs-turks", "Rajputs, Arab and Turkish invasions"),
   ("10-delhi-sultanate", "Delhi Sultanate, administration, economy"),
   ("11-bhakti-sufi", "Bhakti and Sufi movements"),
   ("12-vijayanagara-bahmani-regional", "Vijayanagara, Bahmani, regional kingdoms"),
   ("13-mughals", "Mughal Empire, administration, art"),
   ("14-marathas-later-mughals", "Marathas, decline of Mughals, 18th century"),
  ]),
  ("Modern India", [
   ("15-british-expansion", "European companies, British conquest"),
   ("16-colonial-economy-administration", "Colonial economy, land revenue, constitutional acts"),
   ("17-revolt-1857-reforms", "Revolt of 1857, socio-religious reform movements"),
   ("18-early-nationalism", "INC, Moderates, Extremists, Swadeshi"),
   ("19-gandhian-era", "Gandhian phase: NCM, CDM, Quit India"),
   ("20-revolutionaries-left-partition", "Revolutionaries, leftists, communalism, Partition"),
   ("21-post-independence-consolidation", "Post-independence consolidation, integration of states"),
  ]),
  ("World History", [
   ("22-renaissance-revolutions-industrial", "Renaissance, American/French revolutions, Industrial Revolution"),
   ("23-colonisation-world-wars", "Colonisation, World Wars, Russian Revolution, fascism"),
   ("24-cold-war-decolonisation", "Cold War, decolonisation, political philosophies"),
  ]),
 ])
 S["06-Art-Culture"] = ("Art and Culture (Indian Heritage)", GS, [
  ("Art and Architecture", [
   ("01-architecture", "Temple, cave, Indo-Islamic, colonial architecture"),
   ("02-sculpture-pottery-painting", "Sculpture, pottery, painting"),
  ]),
  ("Performing Arts and Literature", [
   ("03-music-dance-theatre", "Music, dance, theatre, puppetry, cinema"),
   ("04-literature-languages-philosophy", "Literature, languages, schools of philosophy"),
  ]),
  ("Heritage", [("05-festivals-crafts-gi-unesco", "Festivals, crafts, GI tags, UNESCO lists, institutions")]),
 ])
 S["07-Geography"] = ("Geography (Physical, Human, India, World)", GS, [
  ("Physical Geography", [
   ("01-universe-solar-system-earth", "Universe, solar system, earth, latitudes, time"),
   ("02-earth-interior-plate-tectonics", "Earth interior, rocks, plate tectonics, volcanoes, earthquakes"),
   ("03-landforms-geomorphic-processes", "Weathering, erosion, fluvial/glacial/aeolian landforms"),
   ("04-atmosphere-weather-climate", "Insolation, pressure, winds, cyclones, climate classification"),
   ("05-oceanography", "Ocean relief, salinity, currents, tides, resources"),
   ("06-soils-biomes", "Soils, vegetation, biomes"),
  ]),
  ("Indian Geography", [
   ("07-india-physiography-drainage", "Physiography, drainage, rivers"),
   ("08-india-monsoon-soil-vegetation", "Monsoon, climate, soils, natural vegetation"),
   ("09-india-agriculture-resources", "Agriculture, minerals, energy, industries, transport"),
   ("10-india-population-urbanisation", "Population, settlements, urbanisation"),
  ]),
  ("World and Human Geography", [
   ("11-world-regional-resources", "World regions, resources, industries, maps"),
   ("12-geophysical-phenomena-impacts", "Geophysical phenomena, impacts on flora and fauna"),
  ]),
 ])
 S["08-Polity-Governance"] = ("Polity and Governance", GS, [
  ("Constitutional Framework", [
   ("01-historical-background-making", "Historical background, Constituent Assembly, sources"),
   ("02-preamble-features-schedules", "Preamble, features, schedules, citizenship, territory"),
   ("03-fundamental-rights", "Fundamental Rights, writs"),
   ("04-dpsp-fundamental-duties", "DPSP, Fundamental Duties"),
   ("05-amendments-basic-structure", "Amendments, basic structure, landmark cases"),
  ]),
  ("Union and State Government", [
   ("06-president-pm-council", "President, VP, PM, Council of Ministers"),
   ("07-parliament", "Parliament: composition, procedure, committees, privileges"),
   ("08-state-government-ut", "Governor, CM, State Legislature, UTs"),
   ("09-judiciary", "SC, HCs, subordinate courts, PIL, reforms"),
  ]),
  ("Federalism and Local Government", [
   ("10-centre-state-relations", "Centre-State and inter-state relations, Finance Commission"),
   ("11-panchayats-municipalities", "73rd/74th Amendments, PRIs, ULBs"),
  ]),
  ("Bodies, Elections, Governance", [
   ("12-constitutional-statutory-bodies", "Constitutional, statutory, quasi-judicial bodies"),
   ("13-elections-rpa-parties", "Elections, RPA, ECI, parties, reforms"),
   ("14-governance-egovernance-civil-services", "Governance, RTI, citizen charters, e-governance, civil services"),
   ("15-emergency-pressure-groups", "Emergency, pressure groups, miscellaneous"),
  ]),
 ])
 S["09-Economy"] = ("Indian Economy", GS, [
  ("Fundamentals", [
   ("01-basic-concepts-national-income", "Basic concepts, sectors, national income, growth"),
   ("02-planning-development-indicators", "Planning, NITI Aayog, HDI, indicators"),
  ]),
  ("Money, Banking, Finance", [
   ("03-money-banking-rbi-inflation", "Money, banking, RBI, monetary policy, inflation"),
   ("04-financial-markets-insurance", "Capital market, SEBI, insurance, NBFCs, fintech"),
   ("05-public-finance-budget-taxation", "Fiscal policy, budget, FRBM, GST, subsidies"),
  ]),
  ("External Sector", [("06-bop-forex-trade-wto", "BoP, forex, trade, WTO, FDI/FPI, IMF/WB")]),
  ("Sectors", [
   ("07-agriculture-food-security", "Agriculture, MSP, PDS, food security, land reforms"),
   ("08-industry-services-msme", "Industry, services, MSMEs"),
   ("09-infrastructure-energy-transport", "Infrastructure, energy, transport, PPP"),
  ]),
  ("Inclusive Development", [
   ("10-poverty-employment-schemes", "Poverty, unemployment, inclusion, schemes"),
   ("11-reforms-surveys-indices", "Reforms, Economic Survey, reports and indices"),
  ]),
 ])
 S["10-Environment-Ecology"] = ("Environment, Ecology and Biodiversity", GS, [
  ("Ecology", [
   ("01-ecology-ecosystems", "Ecosystems, energy flow, cycles, succession"),
   ("02-biodiversity-hotspots-species", "Biodiversity, hotspots, IUCN, species"),
   ("03-protected-areas-conservation", "Protected areas, Ramsar, projects, conservation"),
  ]),
  ("Climate and Pollution", [
   ("04-climate-change-agreements", "Climate change, UNFCCC, Paris, carbon markets"),
   ("05-pollution-waste", "Air, water, soil, noise pollution, waste management"),
   ("06-laws-eia-institutions", "Environmental laws, EIA, NGT, conventions"),
   ("07-sustainable-development-renewables", "SDGs, renewables"),
  ]),
 ])
 S["11-Science-Technology"] = ("Science and Technology", GS, [
  ("Basic Sciences", [
   ("01-physics-basics", "Mechanics, optics, electricity, nuclear, modern physics"),
   ("02-chemistry-basics", "Matter, reactions, materials, everyday chemistry"),
   ("03-biology-health", "Cells, physiology, diseases, nutrition, vaccines"),
  ]),
  ("Applied Technology", [
   ("04-biotech-genetics", "Biotechnology, GM crops, stem cells, CRISPR"),
   ("05-space-technology", "ISRO missions, satellites"),
   ("06-defence-nuclear", "Defence tech, missiles, nuclear energy"),
   ("07-it-ai-cyber-quantum", "IT, AI, blockchain, quantum, 5G, nano, robotics"),
   ("08-ipr-sci-policy", "IPR, indigenisation, S&T policy"),
  ]),
 ])
 S["12-Internal-Security-Disaster"] = ("Internal Security and Disaster Management", "Mains (+Prelims facts)", [
  ("Internal Security", [
   ("01-extremism-terrorism-insurgency", "LWE, terrorism, insurgency, J&K, North-East"),
   ("02-border-coastal-security", "Border, coastal security, forces and agencies"),
   ("03-cyber-organised-crime", "Cyber security, money laundering, organised crime"),
  ]),
  ("Disaster Management", [("04-disaster-management", "DM Act, NDMA, Sendai, mitigation")]),
 ])
 S["13-International-Relations"] = ("International Relations", "Mains (+Prelims facts)", [
  ("India and the World", [
   ("01-india-neighbourhood", "India and its neighbours"),
   ("02-india-major-powers-regions", "USA, Russia, China, EU, West Asia, Africa, Indo-Pacific"),
   ("03-groupings-institutions", "UN, WTO, BRICS, SCO, QUAD, G20"),
   ("04-diaspora-foreign-policy", "Diaspora, foreign policy evolution, soft power"),
  ]),
 ])
 S["14-Society-Social-Justice"] = ("Indian Society and Social Justice", "Mains (+Prelims facts)", [
  ("Society", [
   ("01-features-diversity-institutions", "Diversity, caste, family, marriage, religion"),
   ("02-women-population-poverty-urban", "Women, population, poverty, urbanisation, migration"),
   ("03-globalisation-secularism-communalism", "Globalisation, secularism, communalism, regionalism"),
  ]),
  ("Social Justice", [
   ("04-welfare-vulnerable-sections", "Welfare schemes, SC/ST/OBC/minorities/disabled"),
   ("05-health-education-hunger-ngos", "Health, education, hunger, NGOs, SHGs"),
  ]),
 ])
 S["15-Ethics-Integrity-Aptitude"] = ("Ethics, Integrity and Aptitude (GS IV)", "Mains", [
  ("Ethics", [
   ("01-ethics-human-interface", "Essence, determinants, consequences of ethics"),
   ("02-attitude-eq-aptitude", "Attitude, aptitude, emotional intelligence"),
   ("03-thinkers-philosophers", "Moral thinkers, Indian and Western philosophers"),
  ]),
  ("Public Service", [
   ("04-public-service-values-probity", "Public service values, probity, corruption"),
   ("05-case-studies", "Case study method and solved cases"),
  ]),
 ])
 S["16-CSAT"] = ("CSAT (Prelims Paper II)", "Prelims (qualifying 33%)", [
  ("Comprehension and Reasoning", [
   ("01-reading-comprehension", "Reading comprehension"),
   ("02-logical-reasoning", "Logical reasoning, syllogisms"),
   ("03-analytical-reasoning", "Arrangements, puzzles, directions, blood relations"),
  ]),
  ("Quantitative", [
   ("04-basic-numeracy", "Number system, percentage, ratio, averages, time and work"),
   ("05-data-interpretation-sufficiency", "Data interpretation, data sufficiency"),
  ]),
  ("Decision Making", [("06-decision-making", "Decision making, interpersonal skills")]),
 ])
 S["17-Essay"] = ("Essay Paper", "Mains", [
  ("Essay", [
   ("01-essay-structure-technique", "Structure, language, introduction, conclusion"),
   ("02-themes-sample-essays", "Recurring themes, quotes, sample essays"),
  ]),
 ])
