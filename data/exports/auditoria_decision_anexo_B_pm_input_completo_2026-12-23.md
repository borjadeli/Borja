# Anexo B — Input COMPLETO del PM (mensaje de usuario), capturado del despertar real (23-12-2026, ~19:41 UTC)

Capturado con el entrypoint real (`ops.correr_semana_v2 --solo-pm`), cortando justo antes de la llamada al modelo: es exactamente lo que lee el PM. Tools disponibles: validar_ips, leer_memo (el memo completo del Analista por ticker), emitir_decision. Diferencia con el input de la decisión de las 19:16 (anexo C): acá la cartera ya incluye SMCI 2% (esa decisión se ejecutó); las fichas son las mismas.

---

Fecha de hoy: 2026-12-23

=== PAQUETE DE DECISIÓN (memoria viva: fichas, zonas, banca, oportunidades, alertas; doc 80 §G) ===
PAQUETE DE DECISIÓN — corte 2026-12-23 (una sola foto)
Equity $103,106 · caja 86% · ETFs heredados 0%

MESA DE ASIGNACIÓN — todo lo que compite por el próximo dólar (ordenado por retorno esperado; es INFORMACIÓN, vos decidís 'EN LUGAR DE QUÉ'. ret_esp (anual) y downside son unidades distintas: NO los dividas, juzgá los dos. La CANASTA ETF es el BENCHMARK del mandato —la vara— NO algo que el código compre por vos; lo que no desplegás en nombres queda en CAJA, tu decisión justificada):
- IREN [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.195 · downside 0.8102
- SMCI [TENENCIA (mantener/aumentar/recortar)] peso 2.0% · ret_esp 0.1944 · downside 0.6121
- ICHR [TENENCIA (mantener/aumentar/recortar)] peso 2.0% · ret_esp 0.1838 · downside 0.5612
- INTR [TENENCIA (mantener/aumentar/recortar)] peso 3.0% · ret_esp 0.1668 · downside 0.4405
- CSU.TO [TENENCIA (mantener/aumentar/recortar)] peso 7.5% · ret_esp 0.1563 · downside 0.0791
- APLD [ENTRAR (en zona)] peso 0.0% · ret_esp 0.1537 · downside 1.0
- AG1.DE [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.1406 · downside 0.5729
- MKSI [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.1273 · downside 0.3749
- GNRC [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.099 · downside 0.3492
- 0522.HK [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.097 · downside 0.3631
- VICR [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0951 · downside 0.7294
- TMDX [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0936 · downside 0.5526
- CRDO [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.092 · downside 0.6421
- TLN [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0911 · downside 0.5569
- NRG [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0906 · downside 0.6337
- EXE [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0853 · downside 0.6383
- 3445.T [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0842 · downside 0.3727
- AAOI [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0832 · downside 0.91
- MTZ [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0762 · downside 0.5323
- ENS [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0754 · downside 0.3122
- IESC [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0736 · downside 0.4593
- ZETA [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.072 · downside 0.5068
- CARR [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0691 · downside 0.1873
- S [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0585 · downside 0.6433
- POET [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0578 · downside 0.4175
- TGB [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0577 · downside 0.7493
- STRL [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0573 · downside 0.6045
- GLXY [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0554 · downside 1.0
- LMND [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0539 · downside 0.5979
- BELFB [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0538 · downside 0.3146
- VST [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0505 · downside 0.625
- BWXT [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0448 · downside 0.3668
- SANM [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0417 · downside 0.6811
- CENX [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0416 · downside 0.6136
- AVAV [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0396 · downside 0.6089
- HIMS [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0217 · downside 1.0
- KLIC [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0201 · downside 0.4397
- CIEN [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0169 · downside 0.7292
- HROW [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0149 · downside 0.7294
- AMKR [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0143 · downside 0.5269
- FN [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0138 · downside 0.5382
- EME [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0117 · downside 0.5673
- ERO [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0067 · downside 0.8398
- OSCR [ENTRAR (fuera de zona)] peso 0.0% · ret_esp 0.0042 · downside 0.8659
- MOD [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0012 · downside 0.5535
- POWL [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0054 · downside 0.7267
- SHMD [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0167 · downside 0.7484
- AXTI [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0177 · downside 0.6615
- SYM [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0407 · downside 0.8789
- UEC [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0457 · downside 0.6565
- WOLF [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0558 · downside 0.9104
- LYC.AX [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0643 · downside 0.5952
- USAR [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0763 · downside 1.0
- LEU [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0783 · downside 0.8717
- MP [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.0879 · downside 0.9177
- OKLO [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.1057 · downside 0.9201
- WULF [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.1062 · downside 0.887
- ASPI [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.1134 · downside 0.9432
- TE [ENTRAR (fuera de zona)] peso 0.0% · ret_esp -0.1517 · downside 1.0
- CANASTA ETF [BENCHMARK del mandato (vara de comparación, no se compra sola)] peso 0.0% · ret_esp — · downside —
- CAJA [OPCIONALIDAD (decisión deliberada, se justifica)] peso 85.6% · ret_esp 0.0433 · downside 0.0

CAJA: rinde 4.33% anual (^IRX, T-bill 13 semanas) — ese es su ret_esp, con downside ~0.
  Costo de oportunidad desde que la caja es material (≥50%, desde 2026-11-04, 49 días): canasta benchmark -7.36% vs caja +0.58% → -7.9 pp.

NOVEDADES POSTERIORES AL DEEP (filings y titulares publicados después de lo que vio la tesis; el mismo día del corte se incluye):
- AAOI:
    · 2026-12-23 Trump Reportedly Says New Chip Export Legislation Could Harm US Industry — Photonic Stocks COHR, AAOI Worst Hit
    · 2026-12-23 Lumentum Is Up 71% This Year, but a China Review Clouds Its Pending Takeover. What Will It Take to Get LITE Stock to $700? - The Globe and M
    · 2026-12-23 China Risk Hangs Over MRVL-LITE Deal, Says Rosenblatt — Flags COHR As Most Exposed To Optical Supply Curbs
    · 2026-12-23 Applied Optoelectronics (AAOI) Down 8.0%, Now Undervalued? - GuruFocus
- AG1.DE:
    · 2026-12-22 AUTO1 Stock surpasses the 13.50 Euro target - AktienCheck.de
- AMKR:
    · 2026-12-23 Here’s Why the Fund Exited Amkor Technology (AMKR) in Q3 - Yahoo Finance
    · 2026-12-23 Here’s Why the Fund Exited Amkor Technology (AMKR) in Q3
- APLD:
    · 2026-12-23 Key facts: APLD's substation expansion approved; Q2 results set Jan. 7; target cut to $22 - TradingView
    · 2026-12-23 Is Cipher Digital Stock Riskier Than You Think?
    · 2026-12-23 CoreWeave Is the Real Winner of Broadcom’s OpenAI Backstop, Not Oracle
    · 2026-12-23 Applied Digital’s $41 Billion in Lease Commitments Isn’t Enough for Jim Cramer
    · 2026-12-23 Applied Digital: A Compelling Entry Point After The AI Rout (Rating Upgrade) (NASDAQ:APLD) - Seeking Alpha
- ASPI:
    · 2026-12-22 Top 3 Materials Stocks That Could Sink Your Portfolio This Month - Benzinga
    · 2026-12-22 PT Andalan Sakti Primaindo Tbk Market Cap – IDX:ASPI - TradingView
    · 2026-12-22 ASP Isotopes Inc. Market Cap – NASDAQ:ASPI - TradingView
- AVAV:
    · 2026-12-23 ‘Europe Continues to Represent a Major Growth Opportunity,’ Says Ondas CEO Eric Brock. ONDS Just Rose 3%. Here’s What It Means for a 65-Year
    · 2026-12-23 ONDS, KTOS, AVAV, UMAC, RCAT Stocks Rise Overnight: Pete Hegseth Says Pentagon Wants To Move From ‘Years’ To ‘Weeks’ In Drone Procurement - 
    · 2026-12-23 Drone Stocks In 2026: How Ondas, Redwire And AeroVironment Stacked Up Against Defense
    · 2026-12-22 Loitering Munition System Market Forecast to Grow from $2.1 Billion (2026) to $6.27 Billion by 2033, Profiling AeroVironment, Elbit Systems,
    · 2026-12-22 Bull Signal Says AeroVironment Stock Ready to Shake Bears - Yahoo Finance
- AXTI:
    · 2026-12-23 Is AXTI Stock’s Fall A Bargain Or A Warning? - Trefis
    · 2026-12-23 Is AXTI Stock's Fall A Bargain Or A Warning?
    · 2026-12-23 AXT (AXTI) Down 15.0%: GF Value $6.38 vs $34.58 - GuruFocus
- BELFB:
    · 2026-12-23 Bel Fuse (BELFB) Down 5.0%: GF Value $113.35 vs $201.39 - GuruFocus
    · 2026-12-22 Bel Fuse Inc. Market Cap – BOATS:BELFB - TradingView
    · 2026-12-18 Bel Fuse (BELFB) Stock Price, News & Analysis - MarketBeat
- BWXT:
    · 2026-12-23 KB Home, BWX Technologies And 3 Stocks To Watch Heading Into Wednesday - Benzinga
    · 2026-12-23 How Will BWX Technologies (NYSE:BWXT) Approach Its New $375 Million Share Repurchase? - Kalkine
    · 2026-12-23 BWXT: BWX Technologies Inc. filed SEC Form 8-K: Other Events, Financial Statements and Exhibits - Quantisnow
    · 2026-12-23 BWX Technologies vs. Rocket Lab: Which Defense Stock Is a Better Buy for 2027?
    · 2026-12-23 BWX Technologies OKs $375M Share Buyback - Briefs Finance
- CARR:
    · 2026-12-23 Can AAON's BASX Boom Offset Softer Commercial HVAC Market Demand?
    · 2026-12-23 A $1.6 Billion Fund Bought These 3 Dividend Stocks Last Quarter
    · 2026-12-22 Carrier Global Corp. Market Cap – BIVA:CARR - TradingView
- CENX:
    · 2026-12-22 Century Aluminum Company Market Cap – BOATS:CENX - TradingView
    · 2026-12-22 Century Aluminum (CENX) Up 4.1%, GF Value Says Overvalued - GuruFocus
- CIEN:
    · 2026-12-23 Will the Santa Claus Rally Happen in 2026? 4 Momentum Stocks to Watch - Zacks Investment Research
    · 2026-12-23 Ciena (CIEN) CEO Smith Sold $45M of Stock; Now $41.2M - FourWeekMBA
    · 2026-12-23 3 Momentum Stocks for 2027 With Earnings Growth Behind the Price Gains
    · 2026-12-22 Zacks.com featured highlights include Methanex, Ciena and Assurant
    · 2026-12-22 Why Retail Investors Are Watching Bloom Energy Stock For AI Data Center Power
- CRDO:
    · 2026-12-23 What Matters Now For Astera Labs Stock?
    · 2026-12-23 Key facts: Credo forecasts sales up about 20%; reports adjusted earnings of $1.36 per share - TradingView
    · 2026-12-23 Credo Technology Group Holding (CRDO) Stock: A Hidden Value Trap? Unpacking the Risks and Rewards - GuruFocus
    · 2026-12-23 Could Buying Credo Technology Today Set You Up for Life? - The Globe and Mail
    · 2026-12-23 Could Buying Credo Technology Today Set You Up for Life?
- EME:
    · 2026-12-23 Can EMCOR Turn $797M in Quarterly Cash Flow Into Shareholder Value?
    · 2026-12-22 Quanta vs. EMCOR: Which Infrastructure Stock Is a Better Buy for 2027? - The Globe and Mail
    · 2026-12-22 Is Comfort Systems Stock Increasing Your Market Risk?
    · 2026-12-22 Here is What to Know Beyond Why EMCOR Group, Inc. (EME) is a Trending Stock
    · 2026-12-22 EMCOR Group, Inc. Market Cap – NYSE:EME - TradingView
- ENS:
    · 2026-12-23 Battery Monitoring Solutions Market Forecast to Grow from $11.22 Billion (2026) to $20.65 Billion by 2031, Profiling Vertiv, Eaton, EnerSys 
- ERO:
    · 2026-12-21 filing 6-K
    · 2026-12-23 Ero Copper (NYSE:ERO) Stock Rating Raised to Hold at Zacks Research - MarketBeat
    · 2026-12-22 Ero Copper faces extended Brazil mine shutdown - Mining.com
    · 2026-12-22 Ero Copper Corp. Market Cap – TSX:ERO - TradingView
    · 2026-12-21 Update on the Tucumã Operation - www.marketscreener.com
    · 2026-12-21 Update on the Tucumã Operation
- EXE:
    · 2026-12-22 Expand Energy Corporation Market Cap – NASDAQ:EXE - TradingView
    · 2026-12-22 Expand Energy Corporation (EXE) Stock forecasts - Yahoo Finance UK
    · 2026-12-22 Expand Energy (NASDAQ:EXE) Stock Jumps 3.5% - Still a Buy? - MarketBeat
    · 2026-12-22 Expand Energy (EXE) Up 5.0%: GF Value $137.79 vs $85.89 - GuruFocus
    · 2026-12-22 Expand Energy (EXE) Stock: A Hidden Value Trap? Unpacking the Risks and Rewards - GuruFocus
- FN:
    · 2026-12-23 Fabrinet (FN) Shares Just Moved, So What Is Driving Attention Now?
- GLXY:
    · 2026-12-23 What Does Galaxy Digital (GLXY) Owe After The $100 Million Court Ruling?
    · 2026-12-23 BitGo Stock Jumps 8% as Galaxy Digital Is Ordered to Pay $100 Million - CryptoRank
- GNRC:
    · 2026-12-23 Race for Reliable Power Is Accelerating: A $200 Billion+ Opportunity Emerges in Mobile Energy Storage - Quantisnow
- HIMS:
    · 2026-12-23 Will Hims & Hers Health stock avoid breaking $12.35 support amid downside risk? - Traders Union
    · 2026-12-23 The parallel clinical and consumer markets for GLP-1RAs
    · 2026-12-23 NYSE Composite Stock in Focus: Hims & Hers Health (NYSE:HIMS) Adds a Novo Nordisk Product to Its Platform - Kalkine Media
    · 2026-12-23 Hims & Hers Health, Inc. (HIMS) is Attracting Investor Attention: Here is What You Should Know
    · 2026-12-23 HNGE's SMB Push Adds a Higher-Margin Growth Channel Beyond Enterprise
- HROW:
    · 2026-12-23 Harrow (NDQ:HROW): The Eye-Care Drug Company Transforming Into a Profit Machine After a Difficult 2026 - Stocks Down Under
    · 2026-12-19 Harrow (HROW) Stock Looks Like A Bargain As Its 5 Year Gain Nears 3x
    · 2026-12-19 HROW Insiders: Returns on Their Buys - GuruFocus
    · 2026-12-18 Will Trial Enrollment Completion Change Harrow (HROW) Narrative
- ICHR:
    · 2026-12-23 Ichor Holdings (ICHR) Down 5.8%, Now Undervalued? - GuruFocus
    · 2026-12-23 ICHR Insiders: Returns on Their Buys - GuruFocus
    · 2026-12-22 Ichor Holdings slides 7% amid weakening semiconductor-sector sentiment (ICHR) - Seeking Alpha
    · 2026-12-22 Ichor Holdings Market Cap – NASDAQ:ICHR - TradingView
    · 2026-12-22 Ichor Holdings (ICHR) Stock Chart & Technical Analysis - StockTitan
- INTR:
    · 2026-12-23 Owl Creek buys $1.74 million in Pyxus International stock - Investing.com
    · 2026-12-23 BLS International stock gains 5% on board's nod to preferential issue of shares - Business Today
    · 2026-12-22 Why is West International stock surging today? - Investing.com
- IREN:
    · 2026-12-23 The Hours Sell. The Buildings Bill. - Quantisnow
    · 2026-12-23 S&P Cuts Nvidia’s Credit Rating Over Its Leadership. That’s Bad Timing for Nvidia’s Plan to Own and Rent Its GPUs
    · 2026-12-23 Iren Is Down Over 80% From Its High. Here's What Has to Happen for the Stock to Double in 2027. - The Globe and Mail
    · 2026-12-23 IREN Stock and ERCOT | What the 3.2 GW Figure Means - Phemex
    · 2026-12-23 IREN Stock Plunges 67% in 2026 but Wall Street Still Sees 339% Upside on $20.3B AI Backlog - BigGo Finance
- KLIC:
    · 2026-12-23 Kulicke & Soffa Industries (KLIC) Down 7.2%, Now Undervalued? - GuruFocus
    · 2026-12-22 Kulicke and Soffa Industries, Inc. Market Cap – NASDAQ:KLIC - TradingView
    · 2026-12-22 Kulicke and Soffa Industries slides 8% amid chip stock pullback (KLIC) - Seeking Alpha
    · 2026-12-22 Kulicke & Soffa Industries (KLIC): A Smart Investment or a Value Trap? An In-Depth Exploration - GuruFocus
    · 2026-12-22 Earnings risks and contrarian picks among mid-cap chip stocks
- LEU:
    · 2026-12-23 Centrus Energy (LEU) Down 3.1%, Now Undervalued? - GuruFocus
- LMND:
    · 2026-12-22 Lemonade, Inc. Market Cap – NYSE:LMND - TradingView
    · 2026-12-22 Lemonade (LMND) Up 3.3%: GF Value $82.98 vs $44.80 - GuruFocus
    · 2026-12-19 Lemonade (LMND) Jumps 6.0%, GF Score 77/100 - GuruFocus
    · 2026-12-18 Lemonade: Premium Growth Accelerates Again (NYSE:LMND) - Seeking Alpha
- LYC.AX:
    · 2026-12-23 Rare earth stocks rally on U.S. chip curbs as China retaliation fears grow
    · 2026-12-23 Rare earth stocks rally on China curb fears. Which setups stand out?
    · 2026-12-23 China weighs rare earth export ban in retaliation for U.S. chip bill - report
- MKSI:
    · 2026-12-23 Rare Earth Curbs Could Reshape Kokusai Electric Stock And Chip Tool Suppliers
    · 2026-12-23 Doubts Over AI Capex Durability Pressured MKS (MKSI)
    · 2026-12-22 MKS Inc. retreats 7% amid tech and semiconductor selling pressure (MKSI) - Seeking Alpha
    · 2026-12-22 MKS Inc. Market Cap – NASDAQ:MKSI - TradingView
    · 2026-12-22 MKS (MKSI) Falls 5.8%, GF Value Says Overvalued - GuruFocus
- MOD:
    · 2026-12-23 Trane Turns Up the Heat With a $6.75 Billion Bet on Data Center Cooling
    · 2026-12-23 MODEXUS SOLUTIONS (NYSE:MOD): Strong Growth Meets High-Quality Technical Setup - ChartMill
    · 2026-12-23 MOD: SEC Form DEFA14A filed by Modexus Solutions Inc. - Quantisnow
- MP:
    · 2026-12-23 Why is MP Materials stock rallying today? - Investing.com
    · 2026-12-23 Why are MP Materials, USA Rare Earth stocks rallying again on Wednesday? - Invezz
    · 2026-12-23 Why Is MP Materials Stock Trading Higher on Wednesday? - TradingView
    · 2026-12-23 Why Is MP Materials Stock Trading Higher on Wednesday? - AOL.com
    · 2026-12-23 Why Is MP Materials Stock Trading Higher on Wednesday?
- MTZ:
    · 2026-12-22 filing 8-K ítems 5.02
    · 2026-12-23 MasTec Director Robert J. Dwyer to Retire on Dec. 31 - StockTitan
    · 2026-12-23 MasTec Announces Retirement of Longtime Board Member Robert J. Dwyer
    · 2026-12-23 Can EMCOR Turn $797M in Quarterly Cash Flow Into Shareholder Value?
    · 2026-12-23 Can AECOM's 13% Backlog Growth Support Its 2027 Revenue Target?
    · 2026-12-22 MasTec Lead Independent Director Robert J. Dwyer to Retire - StockTitan
- NRG:
    · 2026-12-23 filing 8-K ítems 8.01
    · 2026-12-23 Vistra is Down 8% in 2026: Bank of America Predicts 45% Returns in The Next Year
    · 2026-12-23 NRG Energy secures 6,203 MW in PJM capacity auction for 2029-2030 - Investing.com UK
    · 2026-12-23 NRG Energy Clears 6,203 MW in PJM Capacity Auction - TipRanks
    · 2026-12-23 NRG Energy (NRG) Plans a 2027 Dividend Hike. What Would a 2016 Buyer Earn?
    · 2026-12-22 NRG Energy, Inc. Market Cap – NYSE:NRG - TradingView
- OKLO:
    · 2026-12-23 Oklo general counsel sells $2,002 in company stock - Investing.com
- OSCR:
    · 2026-12-23 Here's Why Investors Should Retain Equitable Holdings Stock for Now
    · 2026-12-22 Oscar Health, Inc. Market Cap – NYSE:OSCR - TradingView
    · 2026-12-22 Here's Why Investors Should Stay Neutral on Primerica Stock for Now
    · 2026-12-21 Oscar Health (OSCR) Up 4.8%: GF Value $26.52 vs $26.29 - GuruFocus
- POET:
    · 2026-12-22 POET Technologies Q3FY26 Results: Revenue misses, stock falls 5% - scanx.trade
    · 2026-12-22 POET Technologies Inc. Market Cap – NASDAQ:POET - TradingView
- POWL:
    · 2026-12-23 Mizuho eyes POWL structure to expand U.S. share sales in Japan, Bloomberg reports - Investing.com
    · 2026-12-23 Here's How Much a $1000 Investment in Powell Industries Made 10 Years Ago Would Be Worth Today
    · 2026-12-23 3 Manufacturing Stocks for 2027 as Tariffs Reshape U.S. Supply Chains
    · 2026-12-22 Zacks Industry Outlook Highlights Eaton, Emerson Electric, Powell Industries and Franklin Electric
    · 2026-12-22 Powell Industries (POWL) Declines More Than Market: Some Information for Investors
- S:
    · 2026-12-23 Zillow Stock Is Down 60% as Home Prices Have Their First Monthly Drop in 16 Months - 24/7 Wall St.
    · 2026-12-23 What Is Gilead Stock’s Biggest Opportunity? - Trefis
    · 2026-12-23 Wall Street Banks Are Cashing In on the Wild Swings in Asian Markets - WSJ
    · 2026-12-23 Spotify Stock Is Tuning Up for Its Next Big Breakout - 24/7 Wall St.
    · 2026-12-23 RH Is Planning Without a Housing Recovery. That Could Make the Stock a Buy. - The Motley Fool
- SANM:
    · 2026-12-23 Penguin Solutions' Memory Sales Surge: Can AI Sustain Growth?
    · 2026-12-22 Sanmina Corporation Market Cap – NASDAQ:SANM - TradingView
    · 2026-12-22 Sanmina (SANM) Down 3.3%: GF Value $175.40 vs $176.96 - GuruFocus
    · 2026-12-22 Flex vs. Sanmina: Which Electronics Stock is the Better Buy? - Zacks Investment Research
- SHMD:
    · 2026-12-22 SCHMID: Potential Winner Of Glass Substrate Innovation - Seeking Alpha
    · 2026-12-22 SCHMID: A 2027 Turnaround Semi Play (NASDAQ:SHMD) - Seeking Alpha
    · 2026-12-21 SCHMID Group Director Schmid Reports 539,047 Shares Sold - StockTitan
    · 2026-12-21 SCHMID Group (NASDAQ: SHMD) director sells more than half of one indirect holding - FinancialContent
- SMCI:
    · 2026-12-23 What's Going On With Super Micro Computer Stock Wednesday? - Benzinga
    · 2026-12-23 Super Micro Computer: An Undervalued Play On The AI Server Boom (NASDAQ:SMCI) - Seeking Alpha
    · 2026-12-23 Opinion: DRAM Could See “80 to 100% Year-on-Year Price Revisions,” per BofA’s Vivek Arya. Micron’s Flat Margin Guide Looks Cautious
    · 2026-12-23 Is Super Micro Computer Stock A Buy Right Now? - Trefis
    · 2026-12-23 Is Super Micro Computer Stock A Buy Right Now?
- STRL:
    · 2026-12-23 Can AECOM's 13% Backlog Growth Support Its 2027 Revenue Target?
- SYM:
    · 2026-12-23 SYMBOTIC INC (SYM) Down 9% Since Last Earnings Report: Can It Rebound?
    · 2026-12-22 Symbotic Inc. Market Cap – BOATS:SYM - TradingView
    · 2026-12-22 Symbotic Inc. (SYM) Falls More Steeply Than Broader Market: What Investors Need to Know
    · 2026-12-22 1 New Under-the-Radar Humanoid Robot Stock Just Blew Past Wall Street’s Price Targets
    · 2026-12-21 VNT or SYM: Which Is the Better Value Stock Right Now? - Eastern Progress
- TE:
    · 2026-12-23 Investors Buy High Volume of T1 Energy Call Options (NYSE:TE) - MarketBeat
    · 2026-12-22 TE Connectivity plc (TEL) Stock Forecasts - Yahoo Finance
- TGB:
    · 2026-12-22 Trekor Metals Limited Market Cap – AMEX:TGB - TradingView
    · 2026-12-22 TGB Banquets & Hotels Ltd. Market Cap – NSE:TGBHOTELS - TradingView
- TLN:
    · 2026-12-23 Vistra is Down 8% in 2026: Bank of America Predicts 45% Returns in The Next Year
    · 2026-12-23 Talen Energy stock approaches $454.57 resistance amid strong short-term momentum - Traders Union
    · 2026-12-23 Talen Energy Gains as PJM Auction Results Reinforce Revenue Outlook - Quiver Quantitative
    · 2026-12-23 America’s Largest Power Grid Is Short the Equivalent of 16 Nuclear Reactors. Rolling Blackouts Could Begin in 2027.
    · 2026-12-22 Talen Energy Reports PJM Auction Results for the 2029/2030 Planning Year
- TMDX:
    · 2026-12-22 TransMedics Group, Inc. Market Cap – BMV:TMDX - TradingView
- UEC:
    · 2026-12-22 Uranium Energy Corp. Market Cap – AMEX:UEC - TradingView
    · 2026-12-22 Daily Ratings Dec 21, 2026: ANGX BPRE UEC TROX BBT (NYSE:ANGX) - Seeking Alpha
    · 2026-12-22 ANGX,TROX,UEC,IBTA,NOV,JBL,BGDE,CASY,GSAT,ELMT | Stock Prices | Quote Comparison - Yahoo Finance - Yahoo! Finance Canada
- USAR:
    · 2026-12-23 Why is USA Rare Earth stock surging today? - Investing.com
    · 2026-12-23 Why USA Rare Earth Stock Popped on Wednesday - Yahoo Finance
    · 2026-12-23 Why USA Rare Earth Stock Popped on Wednesday - The Globe and Mail
    · 2026-12-23 Why USA Rare Earth Stock Popped on Wednesday
    · 2026-12-23 Why USA Rare Earth (USAR) Stock Is Soaring Today: China Export Ban Fears - GuruFocus
- VICR:
    · 2026-12-23 Vicor Corporation (VICR) Stock Forecasts - Yahoo! Finance Canada
    · 2026-12-23 Space DC-DC Converter Market Forecast to Grow from $65.36 Million (2026) to $134.43 Million by 2032, Profiling Texas Instruments, Microchip 
- VST:
    · 2026-12-22 filing 8-K ítems 8.01
    · 2026-12-23 X Energy (XE) Could Be 35% Undervalued Following Amazon And Vistra Beaver Valley Plan
    · 2026-12-23 Why Is New Era Energy Stock Soaring Wednesday? - New Era Energy & Digital (NASDAQ:NUAI) - Benzinga
    · 2026-12-23 Which Grid Stock Would Profit Most From PJM's Capacity Shortfall: Vistra (NYSE:VST), Constellation (NASDAQ:CEG) or Babcock & Wilcox (NYSE:BW
    · 2026-12-23 Vistra, Amazon eye 960-MW X-energy SMR deployment in Pennsylvania
    · 2026-12-23 Vistra is Down 8% in 2026: Bank of America Predicts 45% Returns in The Next Year - The Globe and Mail
- WOLF:
    · 2026-12-23 Navitas Semiconductor Just Gained 18% in a Month: Take Profits, or Buy More?
    · 2026-12-23 NVTS Stock Gains 1% After-Hours: Court Freezes Wolfspeed’s Patent Suit Against Navitas
    · 2026-12-23 Is AXTI Stock's Fall A Bargain Or A Warning?
- ZETA:
    · 2026-12-23 Zeta Global Holdings (ZETA) Stock Still Looks Undervalued Despite A 374% Run
    · 2026-12-23 ZETA Maintained by Citigroup at Buy, PT Raised to $45 - GuruFocus
    · 2026-12-23 SYMBOTIC INC (SYM) Down 9% Since Last Earnings Report: Can It Rebound?
    · 2026-12-23 New Analyst Forecast: $ZETA Given $45 Price Target - Quiver Quantitative

VENDIDAS — ¿REABRIR? (lo que vendiste en los últimos 12 meses, con la condición que dejaste escrita al vender y lo que salió DESPUÉS. Si una novedad cumple o acerca tu condición, pedí SOLICITAR_DEEP con esa hipótesis; no se recompra sin ficha vigente):
- ERO vendida el 2026-12-21 a $20.64 · hoy $20.19 (-2.2%) · ficha VIGENTE/RECORTE
    tu condición al vender: «Vender fue un error si SEMAS autoriza la reanudación de Tucumã antes del 2027-03-31 y ERO rinde >15% desde US$20,64 en los 12 meses siguientes sin volver a ≤US$13,5.» (hasta 2027-12-21)
    · 2026-12-21 filing 6-K
    · 2026-12-23 Ero Copper (NYSE:ERO) Stock Rating Raised to Hold at Zacks Research - MarketBeat
    · 2026-12-22 Ero Copper faces extended Brazil mine shutdown - Mining.com
    · 2026-12-22 Ero Copper Corp. Market Cap – TSX:ERO - TradingView
- HIMS vendida el 2026-12-21 a $13.31 · hoy $13.30 (-0.1%) · ficha VIGENTE/RECORTE
    tu condición al vender: «Vender fue un error si el 10-K FY2026 muestra FCF positivo sin el aporte del factoring y la línea RPA renovada en forma comprometida, y HIMS rinde >15% desde $13,31 en 12 meses.» (hasta 2027-12-21)
    · 2026-12-23 Will Hims & Hers Health stock avoid breaking $12.35 support amid downside risk? - Traders Union
    · 2026-12-23 The parallel clinical and consumer markets for GLP-1RAs
    · 2026-12-23 NYSE Composite Stock in Focus: Hims & Hers Health (NYSE:HIMS) Adds a Novo Nordisk Product to Its Platform - Kalkine Media
- OSCR vendida el 2026-12-21 a $25.09 · hoy $26.20 (+4.4%) · ficha VIGENTE/RECORTE
    tu condición al vender: «Vender fue un error si la ganancia operativa GAAP del 1S27 anualiza ≥$780M (el base) con MLR del 1S27 ≤82%, y OSCR rinde >15% desde $25,09 en 12 meses.» (hasta 2027-12-21)
    · 2026-12-23 Here's Why Investors Should Retain Equitable Holdings Stock for Now
    · 2026-12-22 Here's Why Investors Should Stay Neutral on Primerica Stock for Now
- EME vendida el 2026-12-17 a $678.49 · hoy $686.68 (+1.2%) · ficha VIGENTE/RECORTE
    tu condición al vender: «Vender fue un error si EME rinde >15% en 12 meses desde $678 sin tocar la zona ≤$648.» (hasta 2027-12-17)
    · 2026-12-23 Can EMCOR Turn $797M in Quarterly Cash Flow Into Shareholder Value?
    · 2026-12-22 Quanta vs. EMCOR: Which Infrastructure Stock Is a Better Buy for 2027? - The Globe and Mail
    · 2026-12-22 Is Comfort Systems Stock Increasing Your Market Risk?
- SANM vendida el 2026-12-14 a $157.96 · hoy $176.26 (+11.6%) · ficha VIGENTE/RECORTE
    tu condición al vender: «Vender fue correcto si SANM no rinde >15% anualizado desde $163,31 en 12 meses o vuelve a ≤$127 (zona de compra).» (hasta 2027-12-15)
    · 2026-12-23 Penguin Solutions' Memory Sales Surge: Can AI Sustain Growth?
    · 2026-12-22 Sanmina Corporation Market Cap – NASDAQ:SANM - TradingView
    · 2026-12-22 Sanmina (SANM) Down 3.3%: GF Value $175.40 vs $176.96 - GuruFocus
- VST vendida el 2026-12-02 a $134.52 · hoy $148.85 (+10.7%) · ficha VIGENTE/RECORTE
    tu condición al vender: «La venta es correcta si VST no supera un retorno anualizado de 12% desde $133.94 en los próximos 12 meses, o si vuelve a la zona de compra (≤$118.74), donde la recompraría con margen.» (hasta 2027-12-02)
    · 2026-12-22 filing 8-K ítems 8.01
    · 2026-12-21 filing 8-K ítems 7.01,9.01
    · 2026-12-23 X Energy (XE) Could Be 35% Undervalued Following Amazon And Vistra Beaver Valley Plan
    · 2026-12-23 Why Is New Era Energy Stock Soaring Wednesday? - New Era Energy & Digital (NASDAQ:NUAI) - Benzinga
    · 2026-12-23 Which Grid Stock Would Profit Most From PJM's Capacity Shortfall: Vistra (NYSE:VST), Constellation (NASDAQ:CEG) or Babcock & Wilcox (NYSE:BW
- EXE vendida el 2026-12-02 a $88.17 · hoy $84.97 (-3.6%) · ficha VIGENTE/MANTENER
    tu condición al vender: «El deep de refresco confirma, con datos verificados, un EV de ~USD 24-25B, un FCF de mitad de ciclo ≥ USD 1,8B y un VP esperado/precio >1,1. Con eso, EXE vuelve a ser comprable con ≥5%.» (hasta 2027-01-15)
    · 2026-12-16 filing 8-K ítems 5.02,7.01,9.01
    · 2026-12-22 Expand Energy Corporation Market Cap – NASDAQ:EXE - TradingView
    · 2026-12-22 Expand Energy Corporation (EXE) Stock forecasts - Yahoo Finance UK
    · 2026-12-22 Expand Energy (NASDAQ:EXE) Stock Jumps 3.5% - Still a Buy? - MarketBeat
- IESC vendida el 2026-11-25 a $166.04 · hoy $178.83 (+7.7%) · ficha VIGENTE/RECORTE
    tu condición al vender: «(Para recomprar) El operating income FY27 se mantiene ≥$550M con RPO ≥$3B, lo que probaría que el margen de 13-15% no es de un solo año.» (hasta 2027-11-30)
    · 2026-12-17 filing 8-K ítems 5.02,9.01
    · 2026-12-22 Is IES Holdings (IESC) a Bargain After 4.4% Drop? - GuruFocus
    · 2026-12-22 IES Holdings, Inc. Market Cap – NASDAQ:IESC - TradingView
    · 2026-12-22 IES Holdings Director Young Reports Zero Direct Shares - StockTitan
- CIFR vendida el 2026-11-25 a $5.52 · sin ficha
    tu condición al vender: «(Para recomprar) El revenue del Q2-27 es ≥$80M y ningún inquilino ancla renegocia ni reduce MW.» (hasta 2027-08-15)
    · 2026-12-23 NUAI Stock Rallies After New Era Energy Signs $5.2B AI Data Center Lease – Tenant Is ‘Likely Anthropic,’ Says Analyst
    · 2026-12-23 Is Cipher Digital Stock Riskier Than You Think? - Trefis
    · 2026-12-23 Is Cipher Digital Stock Riskier Than You Think?
- MP vendida el 2026-11-13 a $37.45 · hoy $45.26 (+20.9%) · ficha VIGENTE/RECORTE
    tu condición al vender: «MP escala la producción de NdPr hasta un volumen comparable a Lynas y valida el múltiplo actual.» (hasta 2027-12-31)
    · 2026-12-17 filing 8-K ítems 5.02,9.01
    · 2026-12-23 Why is MP Materials stock rallying today? - Investing.com
    · 2026-12-23 Why are MP Materials, USA Rare Earth stocks rallying again on Wednesday? - Invezz
    · 2026-12-23 Why Is MP Materials Stock Trading Higher on Wednesday? - TradingView
- OKLO vendida el 2026-11-03 a $23.52 · hoy $20.46 (-13.0%) · ficha VIGENTE/RECORTE
    tu condición al vender: «Vender es correcto: Oklo no logra la criticidad u operación verificada de Aurora-INL bajo el DOE ni el docketing de la COLA comercial por el NRC antes de la fecha límite.» (hasta 2027-09-30)
    · 2026-11-17 filing 8-K ítems 1.01,9.01
    · 2026-11-06 filing 10-Q
    · 2026-12-23 Oklo general counsel sells $2,002 in company stock - Investing.com
    · 2026-12-22 What a Fuel Pact Really Means for OKLO Stock After Shares Fell 72% in 2026
    · 2026-12-22 Vistra Stock Rose 6.5% On Amazon's Nuclear Power Deal

TENENCIAS (1 línea c/u — tesis / zona / retorno esperado / pérdida bear / falsador / edad de la tesis):
- CSU.TO 7.5% [VIGENTE/COMPRA] ret_esp 0.1563 · bear -0.0791 · rendir 12% a 5a pide ≤ $2,250.60; hoy $1,918.83 (retorno esperado 16%) · falsador: Revenue FY2027 (pack `revenue`) < $14.500M: la reinversión + el orgánico dejaron de componer · tesis de 2026-12-22 · verif PASS · 0 números vs filing, 3/8 solo vs dato de mercado
    variant: nuestra vista: Más bajista que el consenso en crecimiento (revenue 2027 $15,7B vs $16,1B) pero más alcista que el precio: la evidencia operativa (mantenimiento orgánico 4%, cohortes mejorando, despliegue récord) tod · vs consenso: Consenso de 11 analistas (9-nov-2026): revenue 2027 US$16,1B, EPS US$64,63, precio objetivo C$4.019. El precio, en cambio, cotiza a 13,4x EV · lo resuelve: Orgánico de mantenimiento ajustado por FX trimestral de 2027 (≥3% confirma; <0% dos trimestres refuta) y ritmo/retorno del despliegue (FCFA2 (se resuelve 2027-03 (4T26) a 2028-03 (FY2027))
    ⓘ obs. Verificador: central c2: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c3: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c4: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 22% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 23% = juicio fundamentado
    ⓘ obs. Verificador: ajuste de balance 'Holdbacks de adquisiciones (pagos diferidos por negocios ya comprados)' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda
    ⓘ obs. Verificador: ajuste de balance 'Contingent consideration (earn-outs) a valor razonable, no incluida en' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda
    ⓘ obs. Verificador: corrección de un hecho del memo 23-12 (auditorías tanda 4 IA1+IA2, verificado por la consola): el memo dice que Mark Leonard 'sigue como director'. NO: el 27-mar-2026 anunció que no buscaba la reelección y su mandato terminó en la asamblea del 15-may-2026 (los 9 directores electos no lo incluyen); queda como asesor de la estrategia PEMS. Mark Miller es presidente desde sep-2025. La valuación no cambia; pesa en el juicio sobre la sucesión y la delegación.
    ⓘ obs. Verificador: R6 simétrico (23-12, auditoría tanda 4 H4): se aplican $769M de ajustes favorables que se habían rechazado por la clase de la fuente (informe del emisor / DART), la MISMA con la que se aceptaron los pasivos. Ahora rige un único estándar: fidelidad al memo en las dos direcciones.
    ⚖ por escenario a 5a (puente de la ficha, precio $1,918.83): bull $6,240.61 (3.25x, p22) · base $3,976.31 (2.07x, p55) · bear $1,767.03 (0.92x, p23) · E[V] $3,966.32
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$590M Holdbacks de adquisiciones (pagos diferidos por negocios ya comprados) · −$221M Contingent consideration (earn-outs) a valor razonable, no incluida en · +$663M RECLASIFICACIÓN (no es caja): participación atribuible (60,65%) en Ass · +$106M RECLASIFICACIÓN (no es caja): participación de 12,7% en Sabre a valor 
- INTR 3.0% [VIGENTE/COMPRA] ret_esp 0.1668 · bear -0.4405 · rendir 15% a 3a pide ≤ $4.23; hoy $4.05 (retorno esperado 17%) · falsador: ROE anualizado reportado < 14% en DOS trimestres consecutivos, medido hasta los resultados 4T27 (15,8% hoy): el banco deja de ganar su costo de capital · tesis de 2026-12-22 · verif PASS · solo documental (0/8 números contrastados)
    variant: nuestra vista: Base en línea con el consenso 2027 y algo debajo en 2028 (el ROE no va al 26-30% de la dirección mientras la mora suba), pero más alcista que el precio: con solo sostener ROE ~17% y el P/E actual, el  · vs consenso: El sell-side (EPS 2027 ~$0,79, 9 analistas; utilidad 2027 ~R$2,0-2,1B; precios objetivo ~$6,5-7,2) espera que la utilidad siga creciendo ~20 · lo resuelve: Mora >90 días y ROE de 4T26 a 2T27 (pico de mora y ROE ≥16% confirman; ROE <14% dos trimestres refuta) y el rumbo fiscal/cambiario del prime (se resuelve 2027-02 a 2027-08)
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: conteo de acciones reconciliado por CLASE (operador 2026-12-23, verificado en fuente primaria): nota 23.a de los estados intermedios al 30-sep-2026 (sec.gov/Archives/edgar/data/1864163/000207097926000296/a092026_en-isa.htm) Clase A 325.822.548 + Clase B 115.720.675 = 441.543.223 (mismos derechos económicos) ≈ market cap/precio 441.543.231 (0,0%). El feed (325,8M) es solo la Clase A y el XBRL (228,5M, 2022) está vencido; Inter&Co presenta 20-F/6-K, sin conteo por clase en companyfacts → el pipeline no podía reconciliarlo solo. La ficha ya valuaba con 441,5M.
    ⚖ por escenario a 3a (puente de la ficha, precio $4.05): bull $12.24 (3.02x, p20) · base $6.61 (1.63x, p50) · bear $2.27 (0.56x, p30) · E[V] $6.43
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$2,503M RECLASIFICACIÓN (no es caja ni activo): la 'deuda neta' del pack (long · −$72M Compra del 39,75% de Inter Seguros pagada el 1-dic-2026 (posterior al 
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → COMPRA, ret_esp 16.7%): con P(bear) 40% sería MANTENER (ret_esp 14.0%) — juzgá si la P(bear) está fundamentada
- ICHR 2.0% [VIGENTE/COMPRA] ret_esp 0.1838 · bear -0.5612 · rendir 15% a 3a pide ≤ $31.48; hoy $28.86 (retorno esperado 18%) · falsador: GM non-GAAP < 14% en dos trimestres consecutivos (16% hoy) · tesis de 2026-12-18 · verif REVIEW · solo documental (0/6 números contrastados)
    ⓘ obs. Verificador: central c1: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: mid-cycle ebitda $150M SUPERA el récord histórico $121M de la serie — no es normalización sino expansión (revisar)
    ⓘ obs. Verificador: factores_carga asignadas SIN deep el 2026-12-22 (plantilla vieja del goteo no las pedía; a pedido del operador), con la vara de los pares: {'cadena_semis': 1.0, 'ai_datacenter_capex': 0.5}
    ⚖ por escenario a 3a (puente de la ficha, precio $28.86): bull $76.18 (2.64x, p25) · base $51.33 (1.78x, p50) · bear $12.66 (0.44x, p25) · E[V] $47.88
- SMCI 2.0% [VIGENTE/COMPRA] ret_esp 0.1944 · bear -0.6121 · rendir 15% a 3a pide ≤ $29.83; hoy $26.63 (retorno esperado 19%) · falsador: Operating income GAAP FY2028 (10-K FY28, XBRL OperatingIncomeLoss) menor a $3.500M (base $6,57B; bull $9,5B; bear $1,08B; TTM hoy $4,65B). · tesis de 2026-12-23 · verif PASS · 3/8 números vs filing
    variant: nuestra vista: No difiero en la demanda (mi base es más prudente: FY29 plano, GM 10%). Difiero en la asimetría de un integrador cuando el crecimiento se frena: libera capital de trabajo y el FCF acumulado es positiv · vs consenso: El consenso (EPS FY28 $6,95, ventas FY28 $86,4B [TIKR, 15-dic-2026]) y el capex hyperscaler 2027 (+29–58%) son tan o más alcistas que mi bas · lo resuelve: OCF de 2T-4T FY27 sin nuevas emisiones; margen bruto del 2S FY27 ≥~11%; desenlace SDNY/BIS sin cargos corporativos; diversificación del clie (se resuelve feb-2027 a sep-2027)
    ⓘ obs. Verificador: deuda del inventario del Analista ($8,702M) >20% sobre la del pack ($4,717M): los instrumentos citan el filing → se usó la del filing (la mayor, conservadora); el pack estaba atrasado
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 45% = juicio fundamentado · bear 40% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $4,100M SUPERA el récord histórico $2,823M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $26.63): bull $118.36 (4.44x, p15) · base $52.19 (1.96x, p45) · bear $10.33 (0.39x, p40) · E[V] $45.37

BANCA EN ZONA DE COMPRA (candidatas a entrada, tesis vigente — con tesis, pérdida bear y falsador):
- APLD precio 10.68 ≤ compra 10.8546 · ret_esp 0.1537 · bear -1.0 · tesis de 2026-12-23 · verif PASS · 2/8 números vs filing
    tesis: APLD desarrolla y alquila campus de datacenters de IA con potencia contratada en North Dakota y Louisiana, con leases take-or-pay de 15-18 años donde el inquilino paga el fit-out. Tiene 1.560 MW firmados ($35,7B de pagos mínimos en el 10-Q 
    variant: nuestra vista: El contratado IG cubre ~0,64-0,72 del costo total y el E[V] (~$21,8) es ~2x el precio, pero es un residual de alta varianza con bear de cero: lo deciden el crédito de CoreWeave y el costo del próximo  · vs consenso: El precio (−79% desde el máximo) descuenta un evento de crédito de neocloud más una espiral de dilución; Morgan Stanley $22 Equal Weight por · lo resuelve: Decisión de la LPSC sobre el ESA de Cleco; precio del project finance de PF3/DF1; conteo de acciones y precio de la Serie G; crédito de Core (se resuelve LPSC antes del 2027-06-30; project finance 1S CY2027; 10-Q de ene-2027 y abr-2027; CoreWeave continuo.)
    falsador: Acciones en circulación (shares_outstanding) mayores a 410.000.000 antes del 2027-12-31 (base ~385-397M con Serie G a ~$12; bear ≥415M con Serie G a ~$5,5).
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-24, 2026-12-14), pero el deep del 2026-12-23 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
    ⓘ obs. Verificador: puente↔memo CONCILIADO (23-12, dentro del 5%): bull $46.53 vs $46.53,, base $27.01 vs $27.01. Antes no conciliaba porque al puente le faltaba la participación de MAM en TopCo 2; se cargó como claim senior por escenario con los valores del memo.
    ⚖ por escenario a 5a (puente de la ficha, precio $10.68): bull $46.53 (4.36x, p15) · base $27.01 (2.53x, p55) · bear $0.00 (0.00x, p30) · E[V] $21.83
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$2,011M Preferido de MAM en TopCo 2 (redeemable NCI, 12,75% PIK, MOIC mín. 1,8 · −$345M Costos de emisión diferidos netados de la deuda (el pack usa deuda net · −$46M Leasing financiero (corriente $43,49M + LP $2,457M) · −$56M Preferida Serie E-1 (temporary equity) · +$300M Serie G girada después del cierre del 10-Q (PEPA: $1.165M usados al 31 · +$500M Participación en ChronoScale (CHRN, 85,6%) valuada con ~50% de descuen
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → COMPRA, ret_esp 15.4%): con P(bear) 40% sería MANTENER (ret_esp 12.4%) — juzgá si la P(bear) está fundamentada

RADAR (fichas VIGENTE fuera de zona de compra, ordenadas por retorno esperado — el gatillo es la referencia de la ficha, no un precio obligatorio; [bajo 8%] = rinde menos que el mínimo, en un nombre que no tenés):
- IREN [MANTENER] precio 12.34 vs compra 12.185 (+1% del gatillo) · ret_esp 0.195 · bear -0.8102 · tesis de 2026-12-21 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
    ⚖ por escenario a 3a (puente de la ficha, precio $12.34): bull $72.57 (5.88x, p15) · base $18.70 (1.52x, p50) · bear $2.34 (0.19x, p35) · E[V] $21.06
    ⚖ la zona depende de ±10pp de P(bear) (hoy 35% → MANTENER, ret_esp 19.5%): con P(bear) 25% sería COMPRA (ret_esp 22.5%) — juzgá si la P(bear) está fundamentada
- AG1.DE [MANTENER] precio 16.6774 vs compra 16.1386 (+3% del gatillo) · ret_esp 0.1406 · bear -0.5729 · tesis de 2026-12-22 · verif REVIEW · 0 números vs filing, 1/8 solo vs dato de mercado · 1 contradicen
    ⓘ obs. Verificador: central c1: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
    ⚖ por escenario a 4a (puente de la ficha, precio $16.68): bull $50.17 (3.01x, p20) · base $29.84 (1.79x, p55) · bear $7.12 (0.43x, p25) · E[V] $28.23
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$1,739M RECLASIFICACIÓN (no es caja nueva): deuda ABS sin recurso que el pack  · −$39M Leasing corriente que no está en la deuda del pack (Yahoo incluye solo
    ⚖ la zona depende de ±10pp de P(bear) (hoy 25% → MANTENER, ret_esp 14.1%): con P(bear) 15% sería COMPRA (ret_esp 16.3%) — juzgá si la P(bear) está fundamentada
- MKSI [MANTENER] precio 195.13 vs compra 183.7813 (+6% del gatillo) · ret_esp 0.1273 · bear -0.3749 · tesis de 2026-12-18 · verif REVIEW · solo documental (0/6 números contrastados)
    ⓘ obs. Verificador: central c1: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: factores_carga asignadas SIN deep el 2026-12-22 (plantilla vieja del goteo no las pedía; a pedido del operador), con la vara de los pares: {'cadena_semis': 1.0, 'ai_datacenter_capex': 0.5, 'costo_de_capital': 0.5}
    ⚖ por escenario a 3a (puente de la ficha, precio $195.13): bull $392.65 (2.01x, p25) · base $301.70 (1.55x, p50) · bear $121.98 (0.63x, p25) · E[V] $279.51
    ⚖ la zona depende de ±10pp de P(bear) (hoy 25% → MANTENER, ret_esp 12.7%): con P(bear) 15% sería COMPRA (ret_esp 15.1%) — juzgá si la P(bear) está fundamentada
- GNRC [MANTENER] precio 221.53 vs compra 209.2793 (+6% del gatillo) · ret_esp 0.099 · bear -0.3492 · tesis de 2026-12-23 · verif PASS · 3/9 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $1,190M SUPERA el récord histórico $813M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $221.53): bull $451.88 (2.04x, p20) · base $320.79 (1.45x, p50) · bear $144.16 (0.65x, p30) · E[V] $294.02
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$118M Préstamos de corto plazo ($53,1M) + leasing financiero ($91,0M) + otro
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → MANTENER, ret_esp 9.9%): con P(bear) 40% sería RECORTE (ret_esp 7.6%); con P(bear) 20% sería COMPRA (ret_esp 12.0%) — juzgá si la P(bear) está fundamentada
- 0522.HK [MANTENER] precio 10.1478 vs compra 8.8084 (+15% del gatillo) · ret_esp 0.097 · bear -0.3631 · tesis de 2026-12-22 · verif PASS · 0 números vs filing, 1/8 solo vs dato de mercado
    ⓘ obs. Verificador: central c1: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c2: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c6: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c7: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⚖ por escenario a 3a (puente de la ficha, precio $10.15): bull $25.24 (2.49x, p20) · base $12.82 (1.26x, p50) · bear $6.46 (0.64x, p30) · E[V] $13.40
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$52M Dividendo interino 2026 (HK$0,97/acción, HK$406,8M) pagado ~31-ago-202 · +$275M Participación de 18,99% en 603991.SH (asociada recibida por la venta d
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → MANTENER, ret_esp 9.7%): con P(bear) 40% sería RECORTE (ret_esp 7.9%) — juzgá si la P(bear) está fundamentada
- VICR [MANTENER] precio 132.67 vs compra 114.5467 (+16% del gatillo) · ret_esp 0.0951 · bear -0.7294 · tesis de 2026-12-23 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: central c7: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'tech_leader_captura' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base tech_leader_captura (25%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $220M SUPERA el récord histórico $103M de la serie — no es normalización sino expansión (revisar)
    ⓘ obs. Verificador: conteo de acciones reconciliado por CLASE: portada 46.1M (CommonStock 34,430,882 + CommonClassB 11,717,718) ≈ market cap/precio 46.1M; el feed (34.4M) reporta una sola clase → se usa la suma
    ⚖ por escenario a 3a (puente de la ficha, precio $132.67): bull $339.64 (2.56x, p20) · base $176.92 (1.33x, p55) · bear $35.90 (0.27x, p25) · E[V] $174.21
    ⚖ la zona depende de ±10pp de P(bear) (hoy 25% → MANTENER, ret_esp 9.5%): con P(bear) 35% sería RECORTE (ret_esp 6.5%) — juzgá si la P(bear) está fundamentada
- TMDX [MANTENER] precio 96.42 vs compra 74.9796 (+29% del gatillo) · ret_esp 0.0936 · bear -0.5526 · tesis de 2026-12-22 · verif PASS · 2/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⚖ por escenario a 5a (puente de la ficha, precio $96.42): bull $296.17 (3.07x, p20) · base $157.27 (1.63x, p50) · bear $43.14 (0.45x, p30) · E[V] $150.81
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$288M Caja disponible al 30-sep-2026 que el pack no ve (el pack usa liquidez · −$352M Pasivo por leasing financiero del nuevo HQ (opción de compra $374,6M r · −$5M Principal de las notas convertibles 2028 por encima del valor en libro
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → MANTENER, ret_esp 9.4%): con P(bear) 40% sería RECORTE (ret_esp 7.6%) — juzgá si la P(bear) está fundamentada
- CRDO [MANTENER] precio 93.31 vs compra 79.8869 (+17% del gatillo) · ret_esp 0.092 · bear -0.6421 · tesis de 2026-12-22 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 35% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $1,100M SUPERA el récord histórico $480M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $93.31): bull $254.26 (2.72x, p15) · base $143.34 (1.54x, p50) · bear $33.40 (0.36x, p35) · E[V] $121.50
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$10M Contingente en caja (earn-out) de la adquisición de DustPhotonics, a v · −$30M Obligaciones por licencias de tecnología (pagos clasificados en financ
    ⚖ la zona depende de ±10pp de P(bear) (hoy 35% → MANTENER, ret_esp 9.2%): con P(bear) 45% sería RECORTE (ret_esp 5.8%) — juzgá si la P(bear) está fundamentada
- TLN [MANTENER] precio 421.49 vs compra 359.9499 (+17% del gatillo) · ret_esp 0.0911 · bear -0.5569 · tesis de 2026-12-22 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 25% = juicio fundamentado · base 55% = juicio fundamentado · bear 20% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $2,250M SUPERA el récord histórico $761M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $421.49): bull $852.78 (2.02x, p25) · base $539.80 (1.28x, p55) · bear $186.76 (0.44x, p20) · E[V] $547.44
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$1,500M Obligación por la monetización de ingresos de capacidad PJM 2027/28-20 · −$115M Caja usada en el ASR después del cierre: caja no restringida $335M al 
    ⚖ la zona depende de ±10pp de P(bear) (hoy 20% → MANTENER, ret_esp 9.1%): con P(bear) 30% sería RECORTE (ret_esp 6.7%) — juzgá si la P(bear) está fundamentada
- NRG [MANTENER] precio 107.82 vs compra 91.9615 (+17% del gatillo) · ret_esp 0.0906 · bear -0.6337 · tesis de 2026-12-18 · verif REVIEW · 5/9 números vs filing
    ⓘ obs. Verificador: C5: match NO confirma — la referencia del pack (2026-05-06) es anterior al último filing (2026-11-09)
    ⓘ obs. Verificador: central C7: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central C8: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: no-central C9 sin procedencia
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: mid-cycle ebitda $5,000M SUPERA el récord histórico $4,126M de la serie — no es normalización sino expansión (revisar)
    ⓘ obs. Verificador: puente↔memo NO CONCILIADO (R4 sale, 23-12): base puente $142.77 vs memo $156.00, bear puente $33.21 vs memo $45.50 → la ficha valúa con el PUENTE; el memo es el contraste. Zona con el puente: MANTENER (9.1%) · con los valores del memo: MANTENER (11.7%). Juzgá cuál está bien (posible insumo perdido/duplicado, o un derecho de un tercero que el puente no representa).
    ⚖ por escenario a 3a (puente de la ficha, precio $107.82): bull $267.42 (2.48x, p20) · base $149.06 (1.38x, p50) · bear $39.49 (0.37x, p30) · E[V] $139.86
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → MANTENER, ret_esp 9.1%): con P(bear) 40% sería RECORTE (ret_esp 6.1%) — juzgá si la P(bear) está fundamentada
- EXE [MANTENER] precio 84.991 vs compra 71.4287 (+19% del gatillo) · ret_esp 0.0853 · bear -0.6383 · tesis de 2026-12-22 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = juicio fundamentado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
    ⓘ obs. Verificador: balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-20), pero el deep del 2026-12-22 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
    ⓘ obs. Verificador: override de datos re-aplicado (deuda_neta=4,600,000,000, bull.dividends=1,593,000,000, base.dividends=1,593,000,000, bear.dividends=1,061,000,000): deuda ya pagada fuera de la deuda neta (5.475M → 4.600M) y dividendos cobrados por el comprador por escenario (memo) [fuente: 10-Q EXE 3T26 + memo §flujos]
    ⚖ por escenario a 3a (puente de la ficha, precio $84.99): bull $188.13 (2.21x, p20) · base $115.13 (1.35x, p55) · bear $30.74 (0.36x, p25) · E[V] $108.63
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$86M Cesión de cuentas a cobrar de Twin Eagle (MUFG), registrada en otros p
    ⚖ la zona depende de ±10pp de P(bear) (hoy 25% → MANTENER, ret_esp 8.5%): con P(bear) 35% sería RECORTE (ret_esp 5.6%) — juzgá si la P(bear) está fundamentada
- 3445.T [MANTENER] precio 26.5355 vs compra 22.2366 (+19% del gatillo) · ret_esp 0.0842 · bear -0.3727 · tesis de 2026-12-22 · verif PASS · 0 números vs filing, 3/8 solo vs dato de mercado
    ⓘ obs. Verificador: central c4: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c5: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c6: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c7: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
    ⓘ obs. Verificador: ajuste de balance 'Porción de los minoritarios (60,9%) de la caja neta de GRITEK (caja RM' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda
    ⓘ obs. Verificador: ajuste de balance 'Deuda con intereses que el pack no cuenta: ¥19.869M reportados (corrie' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda
    ⚖ por escenario a 3a (puente de la ficha, precio $26.54): bull $55.05 (2.07x, p20) · base $33.91 (1.28x, p55) · bear $16.65 (0.63x, p25) · E[V] $33.82
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$216M Porción de los minoritarios (60,9%) de la caja neta de GRITEK (caja RM · −$58M Deuda con intereses que el pack no cuenta: ¥19.869M reportados (corrie
    ⚖ la zona depende de ±10pp de P(bear) (hoy 25% → MANTENER, ret_esp 8.4%): con P(bear) 35% sería RECORTE (ret_esp 6.5%) — juzgá si la P(bear) está fundamentada
- AAOI [MANTENER] precio 31.65 vs compra 26.4466 (+20% del gatillo) · ret_esp 0.0832 · bear -0.91 · tesis de 2026-12-23 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: central c5: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $300M SUPERA el récord histórico $19M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $31.65): bull $83.61 (2.64x, p20) · base $45.29 (1.43x, p50) · bear $2.85 (0.09x, p30) · E[V] $40.22
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$597M Caja y equivalentes del 10-Q que el pack no ve (su liquidez de $8,189M · +$26M Remanente del tercer ATM liquidado después del cierre (acciones ya inc · −$52M Bank acceptance payable (financiamiento bancario que el pack no cuenta
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → MANTENER, ret_esp 8.3%): con P(bear) 40% sería RECORTE (ret_esp 4.4%) — juzgá si la P(bear) está fundamentada
- MTZ [bajo 8%] precio 182.85 vs compra 149.8652 (+22% del gatillo) · ret_esp 0.0762 · bear -0.5323 · tesis de 2026-12-21 · verif PASS · 2/8 números vs filing
    ⓘ obs. Verificador: central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
    ⓘ obs. Verificador: balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-20, 2026-12-07), pero el deep del 2026-12-21 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
    ⓘ obs. Verificador: 8-K 5.02 del 22-12 (accn 0001193125-26-507024) LEÍDO: retiro del director independiente Robert J. Dwyer (lead independent director) efectivo 31-12-2026. Gobierno, no toca la tesis ni los números → no requiere re-deep (protocolo 23-12).
    ⓘ obs. Verificador: mantenimiento (goteo, EVENTO_INMATERIAL): 8-K 5.02 (22-12): Robert J. Dwyer, director Clase III y lead independent director, se retira del directorio y comités al 31-12-2026, sin desacuerdo con la compañía. No toca CEO/CFO ni ningún número o supuesto de la tesis. [fuente: https://www.sec.gov/Archives/edgar/data/15615/000119312526507024/d156616d8k.htm]
    ⓘ obs. Verificador: mantenimiento (consola, EVENTO_INMATERIAL): Re-liberación 23-12: el poller la volvió a marcar por el MISMO 8-K 5.02 (retiro del director Robert J. Dwyer al 31-12) ya revisado a las 16:20Z — bug corregido: ahora conocido_hasta avanza a la fecha del filing revisado. [fuente: https://www.sec.gov/Archives/edgar/data/15615/000119312526507024/d156616d8k.htm]
    ⚖ por escenario a 3a (puente de la ficha, precio $182.85): bull $362.18 (1.98x, p20) · base $243.84 (1.33x, p55) · bear $85.52 (0.47x, p25) · E[V] $227.93
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$1,250M Préstamo de 364 días por $1.250M para comprar Murphy (refinanciado con · −$259M Earn-outs estimados de adquisiciones (sin tope; rango no descontado $1 · −$147M Interés minoritario (valor libro) que reclama parte del EBITDA consoli
    ⚖ la zona depende de ±10pp de P(bear) (hoy 25% → RECORTE, ret_esp 7.6%): con P(bear) 15% sería MANTENER (ret_esp 10.1%) — juzgá si la P(bear) está fundamentada
- ENS [bajo 8%] precio 133.09 vs compra 117.8033 (+13% del gatillo) · ret_esp 0.0754 · bear -0.3122 · tesis de 2026-12-23 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⚖ por escenario a 3a (puente de la ficha, precio $133.09): bull $238.91 (1.80x, p20) · base $180.53 (1.36x, p50) · bear $91.54 (0.69x, p30) · E[V] $165.51
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$320M Compra comprometida de Ultralife (tender a $16/acción, EV ~$320M incl.
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → RECORTE, ret_esp 7.5%): con P(bear) 20% sería MANTENER (ret_esp 9.4%) — juzgá si la P(bear) está fundamentada
- IESC [bajo 8%] precio 174.91 vs compra 142.3186 (+23% del gatillo) · ret_esp 0.0736 · bear -0.4593 · tesis de 2026-12-23 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: deuda del inventario del Analista ($525M) >20% sobre la del pack ($35M): los instrumentos citan el filing → se usó la del filing (la mayor, conservadora); el pack estaba atrasado
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: corrección 23-12 (auditoría tanda 4, IA2 §7): se quitó la nota 'el excedente ($11M) se financió con deuda'. Era falsa: la caja del pack ($75,8M) es un tag de 2023 y el Analista declara caja pro forma de $194,9M (EX-99.3); las recompras posteriores ($86,8M) entran por caja. La valuación no cambia (la deuda neta ya reflejaba ambos ajustes).
    ⚖ por escenario a 3a (puente de la ficha, precio $174.91): bull $370.16 (2.12x, p20) · base $228.09 (1.30x, p50) · bear $94.58 (0.54x, p30) · E[V] $216.45
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$119M Caja pro forma post-cierre de DBM al 30-sep-2026 ($194,9M, EX-99.3) qu · +$289M Cartera de acciones cotizantes (marketable equity securities, Level 1) · +$88M Participación 12,5% en Jett Texas Company LLC (método de participación · −$87M Recompras posteriores al balance: 350.000 acciones a $248,00 (1-oct a 
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → RECORTE, ret_esp 7.4%): con P(bear) 20% sería MANTENER (ret_esp 9.5%) — juzgá si la P(bear) está fundamentada
- ZETA [bajo 8%] precio 38.05 vs compra 26.7768 (+42% del gatillo) · ret_esp 0.072 · bear -0.5068 · tesis de 2026-12-23 · verif REVIEW · 2/8 números vs filing · 1 contradicen
    ⓘ obs. Verificador: central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle revenue $3,751M SUPERA el récord histórico $1,305M de la serie — no es normalización sino expansión (revisar)
    ⓘ obs. Verificador: balance: el pack tiene 8-K posteriores a su último XBRL (2026-12-02, 2026-12-08), pero el deep del 2026-12-23 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
    ⓘ obs. Verificador: conteo de acciones reconciliado por CLASE (23-12, verificado en la portada del 10-Q accn 0001193125-26-453696): Clase A 231.820.551 + Clase B 23.638.426 = 255.458.977 (+~10,2M por Tealium según el memo) ≈ market cap/precio 262,9M (dentro de ±3%). El XBRL del pack (510,9M) suma DOS veces porque la portada trae además la fila combinada 'CommonClassAAndCommonClassBMember' (bug H1 de la tanda 4); el feed (239,3M) es una sola clase. La ficha ya valuaba con 262,9M.
    ⚖ por escenario a 5a (puente de la ficha, precio $38.05): bull $92.91 (2.44x, p20) · base $59.29 (1.56x, p50) · bear $18.77 (0.49x, p30) · E[V] $53.86
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$53M Pasivos de adquisición (earn-outs de LiveIntent, valor razonable Level · −$175M Efectivo pagado por Tealium al cierre (salida de caja posterior al bal · −$8M Efectivo pagado por Senso Agentic (salida de caja posterior al balance · −$6M Efectivo pagado por Digital Audience (salida de caja posterior al bala
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → RECORTE, ret_esp 7.2%): con P(bear) 20% sería MANTENER (ret_esp 8.8%) — juzgá si la P(bear) está fundamentada
- CARR [bajo 8%] precio 49.87 vs compra 43.3757 (+15% del gatillo) · ret_esp 0.0691 · bear -0.1873 · tesis de 2026-12-22 · verif PASS · 5/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 52% = juicio fundamentado · bear 28% = juicio fundamentado
    ⓘ obs. Verificador: balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-04), pero el deep del 2026-12-22 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
    ⚖ por escenario a 3a (puente de la ficha, precio $49.87): bull $82.92 (1.66x, p20) · base $63.47 (1.27x, p52) · bear $40.53 (0.81x, p28) · E[V] $60.94
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$1,236M Interés minoritario (NCI) a valor económico (~12x la ganancia neta min · −$570M Pasivo AFFF/KFI por acuerdos de litigio ($67M corriente + $503M largo 
    ⚖ la zona depende de ±10pp de P(bear) (hoy 28% → RECORTE, ret_esp 6.9%): con P(bear) 18% sería MANTENER (ret_esp 8.2%) — juzgá si la P(bear) está fundamentada
- S [bajo 8%] precio 34.02 vs compra 22.4745 (+51% del gatillo) · ret_esp 0.0585 · bear -0.6433 · tesis de 2026-12-22 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: deuda del inventario del Analista ($1,438M) >20% sobre la del pack ($0M): los instrumentos citan el filing → se usó la del filing (la mayor, conservadora); el pack estaba atrasado
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle revenue $2,257M SUPERA el récord histórico $1,001M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 5a (puente de la ficha, precio $34.02): bull $91.59 (2.69x, p20) · base $46.49 (1.37x, p50) · bear $12.13 (0.36x, p30) · E[V] $45.20
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$160M Pasivo fiscal con la Autoridad Tributaria de Israel (acuerdo de evalua
- POET [bajo 8%] precio 3.9 vs compra 2.0759 (+88% del gatillo) · ret_esp 0.0578 · bear -0.4175 · tesis de 2026-12-22 · verif REVIEW · solo documental (0/8 números contrastados)
    ⓘ obs. Verificador: c2: match NO confirma — la referencia del pack (2025-12-31) es anterior al último filing (2026-03-31)
    ⓘ obs. Verificador: central c2: contrastado contra el documento presentado en la SEC ('774,372,772' textual en ex99-2.htm) — no contra XBRL
    ⓘ obs. Verificador: central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c4: contrastado contra el documento presentado en la SEC ('33,669,803' textual en ex99-2.htm) — no contra XBRL
    ⓘ obs. Verificador: central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c7: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'tech_leader_captura' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base tech_leader_captura (25%, fila sin verificar) + traslado explicado · base 40% = juicio fundamentado · bear 45% = juicio fundamentado
    ⚖ por escenario a 5a (puente de la ficha, precio $3.90): bull $13.48 (3.46x, p15) · base $5.30 (1.36x, p40) · bear $2.27 (0.58x, p45) · E[V] $5.17
- TGB [bajo 8%] precio 6.02 vs compra 4.6843 (+29% del gatillo) · ret_esp 0.0577 · bear -0.7493 · tesis de 2026-12-22 · verif PASS · 2/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = juicio fundamentado · base 50% = juicio fundamentado · bear 30% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado
    ⚖ por escenario a 3a (puente de la ficha, precio $6.02): bull $13.11 (2.18x, p20) · base $8.10 (1.35x, p50) · bear $1.51 (0.25x, p30) · E[V] $7.12
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$69M Cariboo consideration payable (pagos mínimos y contingentes a Sojitz, 
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → RECORTE, ret_esp 5.8%): con P(bear) 20% sería MANTENER (ret_esp 8.9%) — juzgá si la P(bear) está fundamentada
- STRL [bajo 8%] precio 295.22 vs compra 229.4556 (+29% del gatillo) · ret_esp 0.0573 · bear -0.6045 · tesis de 2026-12-23 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: central c5: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $750M SUPERA el récord histórico $483M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $295.22): bull $629.23 (2.13x, p20) · base $376.20 (1.27x, p50) · bear $116.76 (0.40x, p30) · E[V] $348.97
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$200M Caja de joint ventures de construcción consolidadas (no disponible par · −$49M Earn-outs de CEC y Stone Ridge (valor razonable al adquirir; máximos $
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → RECORTE, ret_esp 5.7%): con P(bear) 20% sería MANTENER (ret_esp 8.3%) — juzgá si la P(bear) está fundamentada
- GLXY [bajo 8%] precio 9.57 vs compra 7.3968 (+29% del gatillo) · ret_esp 0.0554 · bear -1.0 · tesis de 2026-12-23 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: conteo de acciones reconciliado por CLASE: portada 385.7M (CommonClassA 189,140,238 + CommonClassB 196,596,698) ≈ market cap/precio 385.7M; el feed (189.1M) reporta una sola clase → se usa la suma
    ⚖ por escenario a 3a (puente de la ficha, precio $9.57): bull $27.73 (2.90x, p15) · base $12.89 (1.35x, p55) · bear $0.00 (0.00x, p30) · E[V] $11.25
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$100M Fallo BitGo (Delaware Chancery): daños por la fusión terminada en 2022 · −$115M Acuerdo LUNA con el NYAG (provisión descontada; $120M sin descontar, c · −$155M Tax Receivable Agreement · −$350M Marca estimada del 4T26 sobre la cartera de Treasury & Corporate (BTC 
    ⚖ la zona depende de ±10pp de P(bear) (hoy 30% → RECORTE, ret_esp 5.5%): con P(bear) 20% sería MANTENER (ret_esp 9.4%) — juzgá si la P(bear) está fundamentada
- LMND [bajo 8%] precio 44.24 vs compra 34.0535 (+30% del gatillo) · ret_esp 0.0539 · bear -0.5979 · tesis de 2026-12-18 · verif REVIEW · solo documental (0/4 números contrastados)
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: probabilidades DEFAULT (25/50/25 o 30/45/25) sin ancla de tasa base — son juicio, no frecuencia empírica; anclá a una tasa base (ciclos del sector / hit-rate de guías) o declaralo
    ⓘ obs. Verificador: factores_carga asignadas SIN deep el 2026-12-22 (plantilla vieja del goteo no las pedía; a pedido del operador), con la vara de los pares: {'idiosincratico': 1.0, 'costo_de_capital': 0.5}
    ⓘ obs. Verificador: puente↔memo NO CONCILIADO (R4 sale, 23-12): bull puente $88.83 vs memo $81.00, base puente $53.88 vs memo $46.00, bear puente $17.79 vs memo $10.00 → la ficha valúa con el PUENTE; el memo es el contraste. Zona con el puente: RECORTE (5.4%) · con los valores del memo: RECORTE (-0.2%). Juzgá cuál está bien (posible insumo perdido/duplicado, o un derecho de un tercero que el puente no representa).
    ⚖ por escenario a 3a (puente de la ficha, precio $44.24): bull $88.83 (2.01x, p25) · base $53.88 (1.22x, p45) · bear $17.79 (0.40x, p30) · E[V] $51.79
- BELFB [bajo 8%] precio 201.39 vs compra 154.9545 (+30% del gatillo) · ret_esp 0.0538 · bear -0.3146 · tesis de 2026-12-18 · verif REVIEW · solo documental (0/4 números contrastados)
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: mid-cycle ebitda $190M SUPERA el récord histórico $138M de la serie — no es normalización sino expansión (revisar)
    ⓘ obs. Verificador: factores_carga asignadas SIN deep el 2026-12-22 (plantilla vieja del goteo no las pedía; a pedido del operador), con la vara de los pares: {'ciclo_defensa': 1.0, 'ai_datacenter_capex': 0.5}
    ⓘ obs. Verificador: puente↔memo NO CONCILIADO (R4 sale, 23-12): bull puente $308.97 vs memo $270.00, base puente $247.83 vs memo $212.00, bear puente $138.04 vs memo $105.00 → la ficha valúa con el PUENTE; el memo es el contraste. Zona con el puente: RECORTE (5.4%) · con los valores del memo: RECORTE (-0.3%). Juzgá cuál está bien (posible insumo perdido/duplicado, o un derecho de un tercero que el puente no representa).
    ⚖ por escenario a 3a (puente de la ficha, precio $201.39): bull $308.97 (1.53x, p25) · base $247.83 (1.23x, p50) · bear $138.04 (0.69x, p25) · E[V] $235.67
- VST [bajo 8%] precio 148.22 vs compra 122.2964 (+21% del gatillo) · ret_esp 0.0505 · bear -0.625 · tesis de 2026-12-22 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = juicio fundamentado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $7,000M SUPERA el récord histórico $5,924M de la serie — no es normalización sino expansión (revisar)
    ⓘ obs. Verificador: corrección 23-12 (auditoría tanda 4, IA1 §7.1): se quitó 'el excedente se financió con deuda'. Las salidas declaradas ($4.200M) superan la caja del pack ($2.743M): el excedente ($1.457M) entra como deuda neta en el puente, pero el origen de ese financiamiento no está documentado. La valuación no cambia.
    ⚖ por escenario a 3a (puente de la ficha, precio $148.22): bull $260.70 (1.76x, p20) · base $192.33 (1.30x, p55) · bear $55.59 (0.38x, p25) · E[V] $171.82
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$2,200M Contraprestación en efectivo de Cogentrix pagada después del cierre de · −$1,700M Deuda asumida de Cogentrix repagada con caja y líneas de cuentas a cob · −$1,000M Redención de la preferida Serie A · −$1,000M Redención notificada de la preferida Serie B (ejecución no verificada; · −$476M Preferida Serie C remanente (no convertible, 8,875%), senior al común · −$622M Obligación de recompra a plazo del minoritario de Vistra Vision (Nuvee
- BWXT [bajo 8%] precio 137.54 vs compra 111.6523 (+23% del gatillo) · ret_esp 0.0448 · bear -0.3668 · tesis de 2026-12-23 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 22% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 58% = juicio fundamentado · bear 20% = juicio fundamentado
    ⓘ obs. Verificador: balance: el pack tiene 8-K posteriores a su último XBRL (2026-11-03, 2026-11-13), pero el deep del 2026-12-23 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
    ⓘ obs. Verificador: dividendos corregidos 23-12 (auditoría tanda 4, IA1 §7.1): los $324,7M incluían el dividendo pagado el 10-dic ($24,7M), anterior a la compra → se acreditan $300M (2027-29). La salida de caja se mantiene en las distribuciones.
    ⚖ por escenario a 3a (puente de la ficha, precio $137.54): bull $214.34 (1.56x, p22) · base $159.12 (1.16x, p58) · bear $87.09 (0.63x, p20) · E[V] $156.86
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$655M Venta del negocio médico a Nordic Capital (cerrada 1-dic-2026), fuera 
- SANM [bajo 8%] precio 176.96 vs compra 131.5188 (+35% del gatillo) · ret_esp 0.0417 · bear -0.6811 · tesis de 2026-12-22 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 53% = juicio fundamentado · bear 27% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $1,100M SUPERA el récord histórico $863M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $176.96): bull $343.14 (1.94x, p20) · base $219.17 (1.24x, p53) · bear $56.43 (0.32x, p27) · E[V] $200.02
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$261M Earn-out de ZT Systems (contingent consideration a valor razonable; má · −$209M Interés minoritario del JV de India (Reliance 50,1%), a valor libro
- CENX [bajo 8%] precio 27.02 vs compra 20.0791 (+35% del gatillo) · ret_esp 0.0416 · bear -0.6136 · tesis de 2026-12-22 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $394M SUPERA el récord histórico $250M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $27.02): bull $63.29 (2.34x, p20) · base $29.50 (1.09x, p50) · bear $10.44 (0.39x, p30) · E[V] $30.54
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$32M Caja restringida de la venta de Hawesville (solo capex o inversión en  · −$34M Pasivo de recompra de créditos de carbono · −$82M Pensiones y beneficios post-retiro devengados (no corriente)
- AVAV [bajo 8%] precio 139.39 vs compra 93.0789 (+50% del gatillo) · ret_esp 0.0396 · bear -0.6089 · tesis de 2026-12-22 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: central c6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $305M SUPERA el récord histórico $108M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 4a (puente de la ficha, precio $139.39): bull $275.62 (1.98x, p20) · base $182.63 (1.31x, p50) · bear $54.52 (0.39x, p30) · E[V] $162.80
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$68M Inversiones de largo plazo ilíquidas incluidas en la liquidez del pack
- HIMS [bajo 8%] precio 13.13 vs compra 7.2663 (+81% del gatillo) · ret_esp 0.0217 · bear -1.0 · tesis de 2026-12-21 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base gr_sales_20_5y (12%, fila sin verificar) SIN explicar cómo se traslada al caso · base 50% = SIN fundamento · bear 35% = SIN fundamento
    ⓘ obs. Verificador: P(bear) SIN fundamento (ni tasa base del modo de falla ni justificación): es la probabilidad que más mueve el E[V] — tratala como juicio no fundamentado
    ⓘ obs. Verificador: puente↔memo NO CONCILIADO (R4 sale, 23-12): bull puente $49.05 vs memo $53.86, base puente $14.51 vs memo $19.33, bear puente $0.00 vs memo $0.20 → la ficha valúa con el PUENTE; el memo es el contraste. Zona con el puente: RECORTE (2.2%) · con los valores del memo: RECORTE (6.3%). Juzgá cuál está bien (posible insumo perdido/duplicado, o un derecho de un tercero que el puente no representa).
    ⚖ por escenario a 5a (puente de la ficha, precio $13.13): bull $49.05 (3.74x, p15) · base $14.51 (1.11x, p50) · bear $0.00 (0.00x, p35) · E[V] $14.62
- KLIC [bajo 8%] precio 56.27 vs compra 39.28 (+43% del gatillo) · ret_esp 0.0201 · bear -0.4397 · tesis de 2026-12-22 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = juicio fundamentado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: dividendos corregidos 23-12 (auditoría tanda 4, IA1 §5): el memo separa dividendos $130M + recompras en los tres escenarios, pero el campo de dividendos no se extrajo y la regla conservadora (hay recompras → dividendo 0) los perdía (~$2,4/acción).
    ⚖ por escenario a 3a (puente de la ficha, precio $56.27): bull $112.47 (2.00x, p15) · base $60.75 (1.08x, p55) · bear $31.53 (0.56x, p30) · E[V] $59.74
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$57M Corrección de la liquidez del pack: toma $574,2M (CashCashEquivalentsA · −$11M Dividendo por pagar al cierre (declarado el 27-ago-2026, pagado despué
- CIEN [bajo 8%] precio 271.96 vs compra 203.5478 (+34% del gatillo) · ret_esp 0.0169 · bear -0.7292 · tesis de 2026-12-22 · verif PASS · 2/8 números vs filing (+1 vs dato de mercado)
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 22% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 53% = juicio fundamentado · bear 25% = juicio fundamentado
    ⓘ obs. Verificador: dividendos corregidos 23-12 (auditoría tanda 4, IA1 §7.1): las 'distribuciones' de CIEN ($1.200M/$900M/$550M) son RETENCIONES de impuestos por compensación en acciones, no dividendos: el puente las acreditaba al accionista como cobro (regla legacy sin recompras). Se mantiene la salida de caja; no se acredita cobro.
    ⚖ por escenario a 3a (puente de la ficha, precio $271.96): bull $528.51 (1.94x, p22) · base $285.44 (1.05x, p53) · bear $73.66 (0.27x, p25) · E[V] $285.97
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$43M Diferencia nominal−contable de la deuda (costos de emisión diferidos d · −$39M Pasivos por leasing financiero
- HROW [bajo 8%] precio 38.25 vs compra 20.4742 (+87% del gatillo) · ret_esp 0.0149 · bear -0.7294 · tesis de 2026-12-18 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: mid-cycle ebitda $78M SUPERA el récord histórico $32M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 5a (puente de la ficha, precio $38.25): bull $82.90 (2.17x, p20) · base $42.99 (1.12x, p50) · bear $10.35 (0.27x, p30) · E[V] $41.18
- AMKR [bajo 8%] precio 30.25 vs compra 20.758 (+46% del gatillo) · ret_esp 0.0143 · bear -0.5269 · tesis de 2026-12-23 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⚖ por escenario a 3a (puente de la ficha, precio $30.25): bull $62.44 (2.06x, p20) · base $29.58 (0.98x, p50) · bear $14.31 (0.47x, p30) · E[V] $31.57
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$118M Arrendamientos financieros de largo plazo (no incluidos en la deuda de · −$44M Arrendamientos financieros de corto plazo (en gastos devengados, fuera · −$548M Pasivos contractuales por anticipos de clientes: se cancelan con servi
- FN [bajo 8%] precio 350.93 vs compra 240.4384 (+46% del gatillo) · ret_esp 0.0138 · bear -0.5382 · tesis de 2026-12-23 · verif PASS · 2/8 números vs filing (+1 vs dato de mercado)
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 25% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 45% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $609M SUPERA el récord histórico $531M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $350.93): bull $576.10 (1.64x, p25) · base $384.53 (1.10x, p45) · bear $162.05 (0.46x, p30) · E[V] $365.68
- EME [bajo 8%] precio 677.48 vs compra 499.343 (+36% del gatillo) · ret_esp 0.0117 · bear -0.5673 · tesis de 2026-12-21 · verif PASS · 5/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 23% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 27% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $1,785M SUPERA el récord histórico $928M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $677.48): bull $1,080.94 (1.60x, p23) · base $747.55 (1.10x, p50) · bear $293.15 (0.43x, p27) · E[V] $701.54
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$46M Earn-outs de adquisiciones (contingent consideration a valor razonable · −$6M Leasing financiero · −$150M Caja usada en recompras entre el 30-sep y el 23-oct-2026 (~210.765 acc
- ERO [bajo 8%] precio 20.09 vs compra 13.4752 (+49% del gatillo) · ret_esp 0.0067 · bear -0.8398 · tesis de 2026-12-21 · verif PASS · solo documental (0/8 números contrastados)
    ⓘ obs. Verificador: c4: match NO confirma — la referencia del pack (2025-12-31) es anterior al último filing (2026-03-30)
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea
    ⚖ por escenario a 3a (puente de la ficha, precio $20.09): bull $44.90 (2.23x, p20) · base $21.10 (1.05x, p50) · bear $3.22 (0.16x, p30) · E[V] $20.49
- OSCR [bajo 8%] precio 26.39 vs compra 13.3983 (+97% del gatillo) · ret_esp 0.0042 · bear -0.8659 · tesis de 2026-12-21 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: mid-cycle ebitda $500M SUPERA el récord histórico $89M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 5a (puente de la ficha, precio $26.39): bull $60.11 (2.28x, p20) · base $27.73 (1.05x, p50) · bear $3.54 (0.13x, p30) · E[V] $26.95
- MOD [bajo 8%] precio 253.34 vs compra 220.0281 (+15% del gatillo) · ret_esp -0.0012 · bear -0.5535 · tesis de 2026-12-22 · verif PASS · 2/8 números vs filing
    ⓘ obs. Verificador: central c7: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 4% = juicio fundamentado · base 86% = juicio fundamentado · bear 10% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $485M SUPERA el récord histórico $422M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 1a (puente de la ficha, precio $253.34): bull $295.00 (1.16x, p4) · base $267.35 (1.06x, p86) · bear $113.12 (0.45x, p10) · E[V] $253.03
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$199M Pagos en efectivo de SpinCo (Performance Technologies) a Modexus el 1-
- POWL [bajo 8%] precio 165.78 vs compra 94.4007 (+76% del gatillo) · ret_esp -0.0054 · bear -0.7267 · tesis de 2026-12-18 · verif PASS · 7/11 números vs filing
    ⓘ obs. Verificador: central C8: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⚖ por escenario a 3a (puente de la ficha, precio $165.78): bull $275.90 (1.66x, p25) · base $154.70 (0.93x, p55) · bear $45.31 (0.27x, p20) · E[V] $163.12
- SHMD [bajo 8%] precio 2.705 vs compra 1.4883 (+82% del gatillo) · ret_esp -0.0167 · bear -0.7484 · tesis de 2026-12-21 · verif REVIEW · solo documental (0/8 números contrastados) · 1 contradicen
    ⓘ obs. Verificador: central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) SIN explicar cómo se traslada al caso · base 45% = SIN fundamento · bear 35% = SIN fundamento
    ⓘ obs. Verificador: P(bear) SIN fundamento (ni tasa base del modo de falla ni justificación): es la probabilidad que más mueve el E[V] — tratala como juicio no fundamentado
    ⓘ obs. Verificador: override de datos re-aplicado (deuda_neta=18,710,000): Deuda neta del pack ($89,2M) = pasivos financieros CORRIENTES de dic-2025: incluía la obligación con XJ Harbour liquidada en acciones el 16-ene-2026 y warrants a valor razonable (que el puente ya cuenta aparte como instrumentos). Corregida con fuente primaria, convención del puente: deuda sin convertibles €23,4M (30-jun-2026) + arrendamientos €8,3M (30-jun) − caja €18,3M (31-ago) = €13,4M × 1,1394 (tipo del propio prospecto) = $15,27M, + préstamo convertible Black Forest $3,44M (en_deuda_xbrl=True en el inventario). Notas 2028/2029 y warrants quedan como instrumentos. El memo ya lo advertía (memo l.21-26: ~$13,9M sin convertibles). Acciones sin tocar (62,8M al 21-oct). Hallazgo de la consulta forward-looking (IA2 usó los números del memo). [fuente: 6-K SHMD 2026-08-25 EX-99.1 H1-2026 accn 0001104659-26-100518 (deuda €23,4M excl. convertibles; caja €2,3M al 30-jun) + 424B3 2026-10-01 accn 0001104659-26-112578, Capitalization (caja €18,3M al 31-ago; arrendamientos €8,3M; €1=$1,1394)]
    ⓘ obs. Verificador: puente↔memo NO CONCILIADO: el puente difiere >5% del valor del memo en bear -15% (puente $0.68 vs memo $0.80) → la ficha valúa con el PUENTE; el memo es el contraste. Posible insumo perdido o duplicado en la extracción (o un derecho de un tercero que el puente no representa): juzgá cuál está bien
    ⓘ obs. Verificador: zona RECORTE (retorno esperado -1.7%) con el puente · con los valores del memo: RECORTE (-0.5%) — la diferencia no cambia la zona
    ⚖ por escenario a 3a (puente de la ficha, precio $2.71): bull $5.73 (2.12x, p20) · base $2.64 (0.98x, p45) · bear $0.68 (0.25x, p35) · E[V] $2.57
- AXTI [bajo 8%] precio 34.58 vs compra 21.5539 (+60% del gatillo) · ret_esp -0.0177 · bear -0.6615 · tesis de 2026-12-23 · verif PASS · 5/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $120M SUPERA el récord histórico $21M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 3a (puente de la ficha, precio $34.58): bull $63.04 (1.82x, p20) · base $33.32 (0.96x, p50) · bear $11.71 (0.34x, p30) · E[V] $32.78
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$272M Corrección: inversiones de largo plazo contadas dos veces en la liquid · −$8M Preferencia de liquidación de la Serie A (no convertible, senior al co
- SYM [bajo 8%] precio 34.03 vs compra 13.7467 (+148% del gatillo) · ret_esp -0.0407 · bear -0.8789 · tesis de 2026-12-20 · verif PASS · 5/12 números vs filing
    ⓘ obs. Verificador: central C6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: no-central C9 sin procedencia
    ⓘ obs. Verificador: no-central C10 sin procedencia
    ⓘ obs. Verificador: no-central C11 sin procedencia
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: conteo de acciones reconciliado por CLASE: portada 605.7M (CommonClassA 130,791,113 + CommonClassV1 71,353,131 + CommonClassV3 403,559,196) ≈ market cap/precio 606.3M; el feed (130.8M) reporta una sola clase → se usa la suma
    ⚖ por escenario a 5a (puente de la ficha, precio $34.03): bull $67.49 (1.98x, p15) · base $32.17 (0.95x, p50) · bear $4.12 (0.12x, p35) · E[V] $27.65
- UEC [bajo 8%] precio 5.57 vs compra 2.1913 (+154% del gatillo) · ret_esp -0.0457 · bear -0.6565 · tesis de 2026-12-22 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 12% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · base 60% = juicio fundamentado · bear 28% = juicio fundamentado
    ⚖ por escenario a 5a (puente de la ficha, precio $5.57): bull $12.95 (2.32x, p12) · base $3.86 (0.69x, p60) · bear $1.91 (0.34x, p28) · E[V] $4.41
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$97M Participación en Uranium Royalty Corp (URC) a valor razonable · +$37M Inversión en acciones de empresas cotizadas (Anfield y otras) · −$44M Obligación de retiro de activos (ARO, remediación)
- WOLF [bajo 8%] precio 26.96 vs compra 8.1322 (+232% del gatillo) · ret_esp -0.0558 · bear -0.9104 · tesis de 2026-12-23 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 45% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · bear 40% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado
    ⓘ obs. Verificador: balance: el pack tiene 8-K posteriores a su último XBRL (2026-12-17), pero el deep del 2026-12-23 los leyó y los reconcilió (citados en el memo/fuentes; ver ajustes de balance) → no bloquea
    ⓘ obs. Verificador: puente↔memo NO CONCILIADO (R4 sale, 23-12): bull puente $70.71 vs memo $60.50, bear puente $2.42 vs memo $2.30 → la ficha valúa con el PUENTE; el memo es el contraste. Zona con el puente: RECORTE (-5.6%) · con los valores del memo: RECORTE (-7.1%). Juzgá cuál está bien (posible insumo perdido/duplicado, o un derecho de un tercero que el puente no representa).
    ⚖ por escenario a 5a (puente de la ficha, precio $26.96): bull $70.71 (2.62x, p15) · base $19.25 (0.71x, p45) · bear $2.42 (0.09x, p40) · E[V] $20.24
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$200M Colocación privada a Micron (5.721.299 acciones + 2.883.398 warrants p · +$275M Prepago único de renta de Micron por los subarriendos de Mohawk Valley · −$32M Rescate de las New Senior Secured Notes (~$723,7M) por encima de su va · −$148M Principal de las notas remanentes por encima de su valor contable (des · +$197M Créditos fiscales AMIC (48D) por cobrar: $84,4M corto + $112,2M largo 
- LYC.AX [bajo 8%] precio 10.5981 vs compra 5.7083 (+86% del gatillo) · ret_esp -0.0643 · bear -0.5952 · tesis de 2026-12-23 · verif PASS · 0 números vs filing, 2/8 solo vs dato de mercado
    ⓘ obs. Verificador: calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado
    ⚖ por escenario a 3a (puente de la ficha, precio $10.60): bull $15.13 (1.43x, p20) · base $8.33 (0.79x, p55) · bear $4.29 (0.40x, p25) · E[V] $8.68
- USAR [bajo 8%] precio 5.58 vs compra 1.5079 (+270% del gatillo) · ret_esp -0.0763 · bear -1.0 · tesis de 2026-12-22 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: central c8: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · base 55% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: puente↔memo NO CONCILIADO (R4 sale, 23-12): bear puente $0.00 vs memo $0.70 → la ficha valúa con el PUENTE; el memo es el contraste. Zona con el puente: RECORTE (-7.6%) · con los valores del memo: RECORTE (-6.6%). Juzgá cuál está bien (posible insumo perdido/duplicado, o un derecho de un tercero que el puente no representa).
    ⚖ por escenario a 5a (puente de la ficha, precio $5.58): bull $14.39 (2.58x, p15) · base $2.90 (0.52x, p55) · bear $0.00 (0.00x, p30) · E[V] $3.75
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$266M Caja del balance del pack (30-sep-2026) ya consumida entre el 30-sep y · +$285M Neto de la emisión registered direct de 55.350.552 acciones a $5,42 (p
- LEU [bajo 8%] precio 77.36 vs compra 25.5836 (+202% del gatillo) · ret_esp -0.0783 · bear -0.8717 · tesis de 2026-12-23 · verif PASS · 2/9 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 35% = juicio fundamentado
    ⚖ por escenario a 5a (puente de la ficha, precio $77.36): bull $151.99 (1.96x, p15) · base $50.37 (0.65x, p50) · bear $9.93 (0.13x, p35) · E[V] $51.46
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$95M Pago en efectivo por la compra de Westerman, posterior al balance del  · −$29M Principal de los convertibles (2,25% 2030 + 0% 2032) por encima del va · −$71M Obligaciones de salud/vida post-retiro ($68,1M) y pensiones ($2,9M) no
- MP [bajo 8%] precio 40.83 vs compra 16.1558 (+153% del gatillo) · ret_esp -0.0879 · bear -0.9177 · tesis de 2026-12-22 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 20% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: mid-cycle ebitda $400M SUPERA el récord histórico $346M de la serie — no es normalización sino expansión (revisar)
    ⚖ por escenario a 4a (puente de la ficha, precio $40.83): bull $60.72 (1.49x, p20) · base $30.21 (0.74x, p50) · bear $3.36 (0.08x, p30) · E[V] $28.26
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$30M Equipment notes (Caterpillar Financial) en otros pasivos, fuera de lon · −$15M Principal de las 2030 Notes por encima del valor en libros (descuento/
- OKLO [bajo 8%] precio 20.39 vs compra 4.6868 (+335% del gatillo) · ret_esp -0.1057 · bear -0.9201 · tesis de 2026-12-23 · verif PASS · 1/8 números vs filing (+1 vs dato de mercado)
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_nuclear' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 10% = tasa base mega_nuclear (5%, fila sin verificar) + traslado explicado · base 50% = tasa base mega_nuclear (5%, fila sin verificar) + traslado explicado · bear 40% = tasa base mega_nuclear (5%, fila sin verificar) + traslado explicado
    ⚖ por escenario a 5a (puente de la ficha, precio $20.39): bull $49.48 (2.43x, p10) · base $12.12 (0.59x, p50) · bear $1.63 (0.08x, p40) · E[V] $11.66
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$58M Carta de crédito liberada el 13-oct-2026 (caja restringida al 30-sep,  · +$26M Inversiones en acciones no cotizadas (empresas privadas) a valor conta · +$15M Inversiones en acciones cotizadas a valor razonable
- WULF [bajo 8%] precio 9.92 vs compra 4.6573 (+113% del gatillo) · ret_esp -0.1062 · bear -0.887 · tesis de 2026-12-23 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado
    ⚖ por escenario a 3a (puente de la ficha, precio $9.92): bull $16.13 (1.63x, p15) · base $7.87 (0.79x, p55) · bear $1.12 (0.11x, p30) · E[V] $7.08
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): −$493M descuento no amortizado de la deuda (principal $5.725,0M vs valor cont · −$140M pasivos de la compra de Muskie ($50M diferidos + $90M contingentes) · +$273M cuenta a cobrar por la venta de Abernathy · +$458M caja restringida que fondea IDC/DSRA/obra de WULF Compute (excluye col
- ASPI [bajo 8%] precio 2.82 vs compra 0.6208 (+354% del gatillo) · ret_esp -0.1134 · bear -0.9432 · tesis de 2026-12-22 · verif PASS · 3/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 12% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 48% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · bear 40% = juicio fundamentado
    ⓘ obs. Verificador: puente↔memo NO CONCILIADO (R4 sale, 23-12): base puente $1.10 vs memo $1.01, bear puente $0.16 vs memo $0.15 → la ficha valúa con el PUENTE; el memo es el contraste. Zona con el puente: RECORTE (-11.3%) · con los valores del memo: RECORTE (-11.9%). Juzgá cuál está bien (posible insumo perdido/duplicado, o un derecho de un tercero que el puente no representa).
    ⚖ por escenario a 5a (puente de la ficha, precio $2.82): bull $7.94 (2.81x, p12) · base $1.10 (0.39x, p48) · bear $0.16 (0.06x, p40) · E[V] $1.54
- TE [bajo 8%] precio 0.5684 vs compra 0.2008 (+183% del gatillo) · ret_esp -0.1517 · bear -1.0 · tesis de 2026-12-22 · verif PASS · 4/8 números vs filing
    ⓘ obs. Verificador: calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 12% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 45% = juicio fundamentado · bear 43% = juicio fundamentado
    ⓘ obs. Verificador: conteo de acciones corregido a 413.388.132 (23-12, verificado en el prospecto 424B5 accn 0001213900-26-130682: 'Total common stock to be outstanding immediately after this offering 413,388,132 shares', con pre-funded ejercidos, acciones Evervolt en abeyance y el ATM). El feed (360,2M) y la portada del 10-Q (300,6M) quedaron viejos tras +38% de dilución post-30-sep; el memo del Analista parte de 413,39M.
    ⓘ obs. Verificador: aclaración 23-12 (auditoría tanda 4, IA1 B10): las 413.388.132 acciones son el conteo PRO FORMA del 424B5 (supone ejercicio total de los pre-funded, ningún warrant común de la oferta, acciones diferidas de Evervolt y 18.478.777 del ATM), no necesariamente las básicas emitidas hoy. Reemplazan el TOTAL: las acciones de los ajustes de la colocación y del ATM NO se suman encima (la caja sí entra una vez, en la deuda neta).
    ⓘ obs. Verificador: puente↔memo NO CONCILIADO (R4 sale, 23-12): bull puente $1.98 vs memo $1.98 → la ficha valúa con el PUENTE; el memo es el contraste. Zona con el puente: RECORTE (-15.2%) · con los valores del memo: RECORTE (-15.1%). Juzgá cuál está bien (posible insumo perdido/duplicado, o un derecho de un tercero que el puente no representa).
    ⚖ por escenario a 3a (puente de la ficha, precio $0.57): bull $1.98 (3.48x, p12) · base $0.24 (0.43x, p45) · bear $0.00 (0.00x, p43) · E[V] $0.35
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$74M Neto de la colocación del 16/18-dic-2026 (52.568.538 acciones + 21.737 · +$24M Neto estimado del ATM ($25.238.087 brutos al 15-dic-2026, comisión has · −$36M Descuento y costos de emisión no amortizados de la deuda (principal $7 · −$47M Fees acumulados a Trina por no haber vendido el negocio europeo ($2M/m · −$7M Subsidios gubernamentales a devolver (Coweta County), en pasivos de op

FICHAS NO COMPRABLES HOY (tienen deep y ficha, pero el candado NO deja abrir posición — leé el MOTIVO; su valuación puede NO ser limpia, no la uses para sizar). SOLICITAR_DEEP re-hace el ANÁLISIS: sirve si la tesis está vieja o el motivo es del análisis (Verificador/claims). NO arregla un bloqueo de DATOS (conteo de acciones, deuda, flags del pack: eso lo corrige el mantenimiento de fichas) y una tesis reciente sin evento nuevo NO se re-deepea (política de re-deeps). Están acá para que decidas con TODO a la vista:
- 034020.KS [VIGENTE/SALIDA] precio 41.7806 vs compra 12.0828 (+246% del gatillo) · ret_esp -0.1027 · bear -0.8154 · tesis de 2026-12-23 · verif REVIEW · 0 números vs filing, 1/8 solo vs dato de mercado
    ⛔ motivo: VIGENTE en zona SALIDA (sin gatillo de compra activo)
    tesis: Fabricante de equipos nucleares (100% del mercado coreano), turbinas a gas grandes (uno de solo 5 fabricantes en el mundo [DART 3T26]; 25 GT contratadas a sep-26) y de vapor (21,1% de cuota fuera de C
    falsador: EBIT del segmento Doosan Enerbility FY2027 < ₩450.000M (≈USD 336M; margen <~5%): la inflexión de margen no está ocurriendo
    ⓘ obs. Verificador: central c1: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c2: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c3: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c4: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c5: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c6: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado
    ⓘ obs. Verificador: ajuste de balance 'Pasivos por arrendamiento de la matriz (corriente ₩37.335M + no corrie' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda
    ⓘ obs. Verificador: R6 simétrico (23-12, auditoría tanda 4 H4): se aplican $2,159M de ajustes favorables que se habían rechazado por la clase de la fuente (informe del emisor / DART), la MISMA con la que se aceptaron los pasivos. Ahora rige un único estándar: fidelidad al memo en las dos direcciones.
    ⓘ obs. Verificador: puente↔memo CONCILIADO (23-12, dentro del 5%): bull $59.78 vs $60.05,, base $23.68 vs $23.95,, bear $7.71 vs $7.96. Antes la brecha venía de los ajustes favorables rechazados por la clase de la fuente (R6); aplicados, concilia.
    ⚖ por escenario a 5a (puente de la ficha, precio $41.78): bull $59.78 (1.43x, p15) · base $23.68 (0.57x, p55) · bear $7.71 (0.18x, p30) · E[V] $24.30
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$1,670M Participación cotizada en Doosan Bobcat (46.176.250 acciones, 48,23%)  · +$489M Participación cotizada en Doosan Fuel Cell (22.780.229 comunes × ₩28.3 · −$118M Pasivos por arrendamiento de la matriz (corriente ₩37.335M + no corrie
- NBIS [EN_REVISION/RECORTE] precio 93.966 vs compra 47.7003 (+97% del gatillo) · ret_esp 0.0478 · bear -1.0 · tesis de 2026-12-23 · verif PASS · 1/9 números vs filing
    ⛔ motivo: conteo de acciones no reconciliado: market_cap/precio implica 292.9M vs 259.6M del conteo (11%; ¿dual-class o conteo XBRL viejo?) → se usó el implícito
    tesis: Nube de IA full-stack (escisión internacional de Yandex): construye centros de datos propios y alquila colocation, compra GPUs de NVIDIA y vende cómputo con software propio; ~99% de las ventas del 3T2
    falsador: Ventas FY2027 < $9.500M (base $11,0B, bull $12,5B, bear $8,5B; guía $12-13B, consenso ~$12,3B).
    ⓘ obs. Verificador: deuda del inventario del Analista ($14,177M) >20% sobre la del pack ($4,128M): los instrumentos citan el filing → se usó la del filing (la mayor, conservadora); el pack estaba atrasado
    ⓘ obs. Verificador: central c1: contrastado contra el documento presentado en la SEC ('1,962.1' textual en tm2629571d1_ex99-2.htm) — no contra XBRL
    ⓘ obs. Verificador: central c1: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c3: contrastado contra el documento presentado en la SEC ('7,425.6' textual en nbis-ex99d1.htm) — no contra XBRL
    ⓘ obs. Verificador: central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c4: contrastado contra el documento presentado en la SEC ('14,162.8' textual en nbis-ex99d2.htm) — no contra XBRL
    ⓘ obs. Verificador: central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c5: contrastado contra el documento presentado en la SEC ('15,430.7' textual en nbis-ex99d1.htm) — no contra XBRL
    ⓘ obs. Verificador: central c5: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: central c6: contrastado contra el documento presentado en la SEC ('292,902,405' textual en tm2629571d1_ex99-1.htm) — no contra XBRL
    ⓘ obs. Verificador: central c6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL
    ⓘ obs. Verificador: calibración bull (D3): ancla 'tech_leader_captura' no verificada contra la fuente — informa, no gatea
    ⓘ obs. Verificador: respaldo de las probabilidades: bull 15% = tasa base tech_leader_captura (25%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 35% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado
    ⚖ por escenario a 5a (puente de la ficha, precio $93.97): bull $406.49 (4.33x, p15) · base $115.44 (1.23x, p50) · bear $0.00 (0.00x, p35) · E[V] $118.69
    ⚖ ajustes del balance inicial (fuera del FCF, sobre la deuda neta de hoy): +$3,748M Caja y equivalentes al 30-sep-2026 que el pack no ve (el pack usa el b · +$1,200M Participaciones no operativas (ClickHouse y otras; inversiones en títu

OPORTUNIDADES NUEVAS (sin ficha, abajo del corte de auto-deep) — si alguna te interesa, SOLICITAR_DEEP (no se puede comprar sin ficha):
- 000660.KS score 0.4996 [None] · V 0.961 · M 0.961 · C 0.135 · A 1.0
    datos: mkt_cap $643.5B · EV/ventas 2.85x · crec_yoy 307% · brecha 301% · runway N/D
- MU score 0.4951 [None] · V 0.9481 · M 0.9481 · C 0.135 · A 1.0
    datos: mkt_cap $911.7B · EV/ventas 6.33x · crec_yoy 256% · brecha 227% · runway N/D
- 3081.TWO score 0.4906 [None] · V 0.9351 · M 0.9351 · C 0.135 · A 1.0
    datos: mkt_cap $4.6B · EV/ventas 34.76x · crec_yoy 258% · brecha 161% · runway N/D
- SNDK score 0.486 [None] · V 0.9221 · M 0.9221 · C 0.135 · A 1.0
    datos: mkt_cap $105.1B · EV/ventas 4.94x · crec_yoy 175% · brecha 154% · runway N/D
- 7826.T score 0.4745 [None] · V 0.8831 · M 0.8961 · C 0.135 · A 1.0
    datos: mkt_cap $1.4B · EV/ventas 2.09x · crec_yoy 100% · brecha 102% · runway N/D
- DLO score 0.4745 [None] · V 0.8961 · M 0.8831 · C 0.135 · A 1.0
    datos: mkt_cap $3.7B · EV/ventas 1.87x · crec_yoy 97% · brecha 102% · runway N/D
- EQT score 0.4611 [Gas natural (producción y midstream)] · V 0.8563 · M 0.8483 · C 0.135 · A 1.0
    datos: mkt_cap $29.4B · EV/ventas 4.03x · crec_yoy 64% · brecha 49% · runway N/D
- PNG.V score 0.4605 [None] · V 0.8312 · M 0.8701 · C 0.135 · A 1.0
    datos: mkt_cap $0.9B · EV/ventas 7.25x · crec_yoy 97% · brecha 63% · runway N/D
- KLAR score 0.4556 [None] · V 0.8701 · M 0.8052 · C 0.135 · A 1.0
    datos: mkt_cap $5.9B · EV/ventas 0.45x · crec_yoy 55% · brecha 89% · runway N/D
- HBM score 0.4329 [Cobre] · V 0.7586 · M 0.7921 · C 0.135 · A 1.0
    datos: mkt_cap $8.4B · EV/ventas 2.99x · crec_yoy 43% · brecha 26% · runway N/D
- VIAV score 0.4107 [Equipos de test óptico] · V 0.6667 · M 0.7697 · C 0.135 · A 1.0
    datos: mkt_cap $8.9B · EV/ventas 5.77x · crec_yoy 40% · brecha 14% · runway N/D
- ALAB score 0.4043 [Retimers PCIe/CXL/Ethernet] · V 0.5345 · M 0.9157 · C 0.135 · A 1.0
    datos: mkt_cap $42.1B · EV/ventas 47.71x · crec_yoy 115% · brecha 1% · runway N/D
- AVGO score 0.3898 [None] · V 0.5195 · M 0.8442 · C 0.135 · A 1.0
    datos: mkt_cap $1870.8B · EV/ventas 17.83x · crec_yoy 67% · brecha -0% · runway N/D
- NVMI score 0.385 [Metrología e inspección] · V 0.6322 · M 0.6685 · C 0.135 · A 1.0
    datos: mkt_cap $10.4B · EV/ventas 10.53x · crec_yoy 31% · brecha 11% · runway N/D
- MTX.DE score 0.3826 [None] · V 0.7792 · M 0.5325 · C 0.135 · A 1.0
    datos: mkt_cap $17.4B · EV/ventas 1.83x · crec_yoy 27% · brecha 33% · runway N/D

DOSSIERS YA ANALIZADOS (el comité los investigó pero NO son ficha viva comprable — tesis sin promover o vencida). NO se pueden comprar sin refrescar; si alguno te interesa, SOLICITAR_DEEP para volverlo ficha viva. Ordenados del dossier MÁS VIEJO al más nuevo:
- ON · dossier 2026-11-03 (50d) · verif REVIEW
- EQT · dossier 2026-11-25 (28d) · verif REVIEW
- NVT · dossier 2026-11-25 (28d) · verif REVIEW
- COHR · dossier 2026-11-26 (27d) · verif REVIEW
- LITE · dossier 2026-11-26 (27d) · verif PASS
- MRVL · dossier 2026-11-26 (27d) · verif REVIEW
- MU · dossier 2026-11-27 (26d) · verif REVIEW
- BESI.AS · dossier 2026-12-02 (21d) · verif REVIEW
- RKLB · dossier 2026-12-02 (21d) · verif REVIEW
- ASTS · dossier 2026-12-03 (20d) · verif REVIEW
- VIAV · dossier 2026-12-03 (20d) · verif PASS
- PRIM · dossier 2026-12-03 (20d) · verif REVIEW
- NXE · dossier 2026-12-03 (20d) · verif REVIEW
- CCJ · dossier 2026-12-03 (20d) · verif REVIEW
- WWD · dossier 2026-12-03 (20d) · verif PASS
- CACI · dossier 2026-12-03 (20d) · verif REVIEW
- NVMI · dossier 2026-12-03 (20d) · verif PASS
- ALAB · dossier 2026-12-03 (20d) · verif PASS
- CIFR · dossier 2026-12-04 (19d) · verif REVIEW
- WCC · dossier 2026-12-07 (16d) · verif PASS
- CRWV · dossier 2026-12-14 (9d) · verif PASS
- SILC · dossier 2026-12-14 (9d) · verif PASS
- FTNT · dossier 2026-12-15 (8d) · verif REVIEW
- PYPD · dossier 2026-12-15 (8d) · verif REVIEW
- SE · dossier 2026-12-15 (8d) · verif REVIEW

ALERTAS:
- [entrada] APLD ficha en zona COMPRA

MEMORIA POR NOMBRE (tu historial — continuidad, NO una orden; podés cambiar de opinión diciendo QUÉ cambió):
- ICHR:
    tesis ORIGINAL de entrada (2026-12-23): Integrador WFE con caja neta de $94M, comprado 12% debajo de mi venta y debajo del gatillo. El E[V] da ~18% a 3 años con el bear anclado al 
    última (2026-12-23): mantener · conv 0.35 · Integrador WFE con caja neta: el E[V] da ~18%/año a 3 años con el bear anclado al valle 2023-24.
    tu falsador: La tesis está mal si el revenue del 4T26 queda <$330M, o si el margen bruto non-GAAP queda <14% dos trimestres seguidos. (límite 2027-11-30)
- INTR:
    tesis ORIGINAL de entrada (2026-12-23): Banco digital con fondeo a 70% del CDI y eficiencia de 42%, a P/B 0,91x y ~5x el P/E 2027. El precio descuenta ROE estancado y Brasil caro p
    última (2026-12-23): mantener · conv 0.42 · Banco digital a P/B 0,91x y ~5x el P/E 2027: el precio descuenta un ROE estancado y Brasil caro; con ROE ~17% el base vale $6,6.
    tu falsador: La tesis está mal si el ROE anualizado reportado queda <14% dos trimestres seguidos, o si el costo del riesgo all-in queda >7% dos trimestre (límite 2028-02-28)
- CSU.TO:
    tesis ORIGINAL de entrada (2026-12-22): Compounder de VMS por asignación de capital: 77% recurrente, el orgánico de mantenimiento nunca fue negativo en 10 años y la reinversión rin
    última (2026-12-23): mantener · conv 0.55 · Compounder de VMS por asignación de capital; a 13,6x EBITDA atribuible el precio descuenta una desaceleración fuerte del compounding por mie
    tu falsador: La tesis está mal si el orgánico de mantenimiento ajustado por FX queda <0% dos trimestres seguidos, o si el revenue FY2027 queda <$14.500M. (límite 2027-12-31)
- SMCI:
    tesis ORIGINAL de entrada (2026-12-23): Integrador de IA a ~4x P/E forward con acciones diluidas. El precio descuenta una caída de ~2/3 del EBITDA o que la caja nunca llegue al com
    última (2026-12-23): comprar · conv 0.3 · Integrador de IA a ~4x P/E forward con acciones diluidas. El precio descuenta una caída de ~2/3 del EBITDA o que la caja nunca llegue al com
    tu falsador: La tesis está mal si se cumple cualquiera de estas condiciones: (a) el margen bruto GAAP trimestral queda <9,5% dos trimestres seguidos en F (límite 2028-09-15)
- AG1.DE:
    última (2026-12-22): comprar [NO ejecutada — el gate la frenó; NO es una orden pendiente] · conv 0.4 · Plataforma de usados líder en Europa, sin deuda corporativa (caja neta corporativa €604M, ABS sin recurso según el AR auditado de KPMG), com
    después corriste el PM 3 veces SIN operar AG1.DE (última: 2026-12-23 19:16Z).
    lo que escribiste de AG1.DE el 2026-12-23 19:16Z: «Próximos puntos: APLD el 7-ene, CTBC de SMCI el 22-ene, votación del autorizado de SMCI el 4-feb, 4T de ICHR, SMCI e INTR en feb, AG1.DE el 24-feb, CSU en mar. ¿Por qué esta cartera es superior a la actual? Pone 2% del NAV en el nombre de mayor retorno esperado en zona (~17% contra 4,33% de la caja), con un bear acotado a ~1,2% del NAV y la carga de semis/IA de la cartera en ~4%.»
    tu falsador: La tesis está mal si el EBIT IFRS FY2027 queda < €150M. Checkpoints: en la guía 2027 (24-feb-2027), un punto medio de adj EBITDA < €280M (mi (límite 2028-03-31)
- CAJA:
    última (2026-12-23): caja · conv 0.5 · Opcionalidad deliberada: precios de entrada IREN $12,19, AG1.DE €16,14, MKSI $183,8, GNRC $209,3; APLD con <400M acciones o ≤$9,5; aumento d
    tu falsador: Estar ~85% en caja es un error si al 2027-03-31 la canasta sube >10% desde hoy Y IREN o MKSI rinden >20% sin tocar sus gatillos. (límite 2027-03-31)
- MKSI:
    última (2026-12-21): caja · conv 0.6 · Semicap de calidad con IP y desapalancamiento, pero a $210 el precio descuenta buena parte del upcycle; espero el gatillo de $183.
    tu falsador: No entrar es un error si MKSI rinde >15% en 12 meses desde $209,73 sin tocar $183. (límite 2027-12-21)
- OSCR:
    última (2026-12-21): vender · conv 0.55 · El ganador relativo del repliegue de la oferta del ACA, pero el margen de 2026 es pico; la valuación supone expansión del margen sobre el ré
    tu falsador: Vender fue un error si la ganancia operativa GAAP del 1S27 anualiza ≥$780M (el base) con MLR del 1S27 ≤82%, y OSCR rinde >15% desde $25,09 e (límite 2027-12-21)
- HIMS:
    última (2026-12-21): vender · conv 0.6 · La premisa de entrada (FCF fuerte, barata en EV/ventas) quedó refutada por el EV real con deuda neta y por un FCF que depende de factoring n
    tu falsador: Vender fue un error si el 10-K FY2026 muestra FCF positivo sin el aporte del factoring y la línea RPA renovada en forma comprometida, y HIMS (límite 2027-12-21)
- ERO:
    última (2026-12-21): vender · conv 0.65 · La tesis original ('bajo costo + inflexión de FCF a ~4x EBITDA') se deterioró: Tucumã, ~50% del cobre, está parada sin fecha, el cobre bajó 
    tu falsador: Vender fue un error si SEMAS autoriza la reanudación de Tucumã antes del 2027-03-31 y ERO rinde >15% desde US$20,64 en los 12 meses siguient (límite 2027-12-21)
- EME:
    última (2026-12-17): vender · conv 0.55 · Compounder MEP de calidad real, pero a un precio justo para el valor (fairly valued) y apalancado al capex de IA. No le gana a la caja.
    tu falsador: Vender fue un error si EME rinde >15% en 12 meses desde $678 sin tocar la zona ≤$648. (límite 2027-12-17)
- IREN:
    última (2026-12-14): caja · conv 0.25 · Neocloud con backlog Microsoft, pero no la compro sin modelar la convertible de US$3B y la dilución. Queda pendiente de deep.
    tu falsador: No entrar es correcto salvo que el deep, con la convertible y Mirantis modelados, dé VP/precio ≥1,3 y que IREN no emita más equity antes de  (límite 2027-06-30)

TUS PEDIDOS DE DEEP (últimos 14 días) — qué pasó con cada uno. Un re-deep solo corre por CADENCIA (nombre sin deep, tesis de 90+ días, ficha legacy, o un EVENTO posterior a la tesis que la puso EN_REVISION); los resultados y eventos materiales re-encolan el deep SOLOS. Lo demás se descarta: decidí con la ficha que hay y tu juicio.
- ICHR (pedido 2026-12-23): DESCARTADO — operador 2026-12-23: los re-deeps no tienen sentido sin cambio de método o dato nuevo (deep del 18-12); el 4T26 lo dispara la cadencia normal
- MKSI (pedido 2026-12-23): DESCARTADO — operador 2026-12-23: los re-deeps no tienen sentido sin cambio de método o dato nuevo (deep del 18-12); el 4T26 lo dispara la cadencia normal
- LITE (pedido 2026-12-22): PENDIENTE
- HBM (pedido 2026-12-22): PENDIENTE
- DLO (pedido 2026-12-22): PENDIENTE
- NVMI (pedido 2026-12-22): PENDIENTE
- KLAR (pedido 2026-12-22): PENDIENTE
- KLIC (pedido 2026-12-21): HECHO — ficha VIGENTE
- MP (pedido 2026-12-21): HECHO — ficha VIGENTE
- TMDX (pedido 2026-12-21): HECHO — ficha VIGENTE
- INTR (pedido 2026-12-21): HECHO — ficha EN_REVISION
- CARR (pedido 2026-12-21): HECHO — ficha VIGENTE

APRENDIZAJE — cómo te fue por TIPO de decisión (excedente vs el contrafáctual: comprar/aumentar vs CAJA · vender/recortar vs SEGUIR TENIENDO; desde tu ÚLTIMA decisión, NO desde la compra). Es para CALIBRAR, no para frenarte; con pocas empresas es ruido:
- vender: excedente medio -3.8% · mediana -2.8% · 10 empresas
- comprar: excedente medio +38.6% · mediana +38.6% · 2 empresas ⚠ n chico (ruido, no concluyas)

=== CARTERA ACTUAL (caja 85.6%) ===
- CSU.TO: 7.5%
- ICHR: 2.0%
- INTR: 3.0%
- SMCI: 2.0%

=== ALERTAS DE LA CORRIDA ANTERIOR (resolvé o tené en cuenta) ===
- SMCI: entrada 2.0% por debajo del piso guía 5% — opcionalidad/chica, el PM la justifica (el Auditor la revisa)
- ICHR: Verificador REVIEW — entrada/aumento MARCADO (no termina en posición grande)
- ICHR: entrada 2.0% por debajo del piso guía 5% — opcionalidad/chica, el PM la justifica (el Auditor la revisa)
- INVARIANTE POST-TRADE: stubs sub-piso en el estado final — ICHR 2.0%, INTR 3.0%, SMCI 2.0% (piso 5%; no se auto-corrige, lo revisa el PM/Auditor)
- 2 predicciones vencidas SIN resolver (correr el ciclo de resolución): CAJA[falsador], EXE[falsador]

=== MEMO MACRO ===
(sin memo)

=== TU TRACK RECORD (información, no instrucción) ===
(histórico insuficiente: 0 falsadores resueltos, se necesitan ≥20)

=== DOSSIERS VIGENTES ===
### OKLO  [PASS]  (convicción analista 0.35)
- Negocio/posición: Desarrollador pre-revenue de reactores rápidos de sodio Aurora (15-75 MWe) con modelo dueño-operador: vende energía por PPA y captura todo el margen de la planta, pero carga todo el riesgo de construcción, combustible y operación; integrado en combustible e isótopos. El revenue de hoy ($1,9M en el 3T26) es de ingenierías adquiridas y no valida la tesis. La ventaja propia es el camino DOE para la primera unidad (NSDA/PDSA aprobados 2026), 5 t de HALEU asignadas y la ejecución de Groves-1; no controla el cuello (HALEU = Centrus/DOE, red = PJM, demanda = Meta). El valor depende de costo/kW × precio de PPA, ninguno divulgado: a $7.000/kW (Piper Sandler) el rendimiento EBITDA ~7,4% no crea valor; el comparable listado NuScale cotiza ~1x su caja (prensa dic-2026, vigencia no comprobada).
- Valuación que exige el precio: Precio $20,39 (−82% desde $115,72), market cap $3.982M, EV ~$852M, P/B 1,09x; sin EBITDA ni utilidad (P/E y EV/EBITDA no aplican). La caja ($16/acción) no es piso: está comprometida a capex FOAK y ~$290M/año de overhead. Rendir 0%/año a 5 años exige equity 2031 de ~$5,1B (~1,7x el patrimonio contable de 2031 de la base); rendir el hurdle de 20% exige E[V] ≥$50,7 = el bull con certeza (P implícita 0,31 para 0%, >1 para 20%).
- Bull: Aurora-ID opera en 2029 a ~$5.000/kW, Meta firma PPA vinculante a ~$125/MWh y la fase 1 (4×75 MWe) entra en 2030-31 con project finance; revenue 2031 $500M y un pipeline de ~2 GW contratados con spread positivo. Valor ~$49,5/acción tras emitir $1,5B de equity.
- Bear: La tesis falla: Aurora-ID sin operación comercial en el horizonte o con problemas mayores y sobrecosto a ~$2B, Meta no firma PPA para construir, el take-or-pay de HALEU se paga igual y el management gasta hasta 2029. Queda caja remanente + un negocio chico de isótopos: ~$1,63/acción (−92%).
- Falsador del analista: Revenue GAAP FY2030 (XBRL del 10-K FY2030) menor a $45M (base $70M, bull $230M, bear ~$35M): Aurora-ID no vendió energía de forma relevante en 2030. (límite 2031-03-31)
- Red flags: dilucion[alta], costo_y_calendario_FOAK[alta], compromiso_combustible[media], regulatorio_politico[media], cliente_no_vinculante[media], brecha_informativa[media], venta_insiders[baja]
- Underwriting: arquetipo pre_revenue · métrica obligatoria funding_gap hasta breakeven de caja (USD) [1200000000.0–3500000000.0] · pérdida permanente si: La caja de $3,1B se gasta en un FOAK que no llega a operar o no paga su costo de capital y en ~$290M/año de overhead; el accionista queda con caja remanente diluida por emisiones a precios bajos (~$1,6/acción).
- Falsadores secundarios: Al 2027-12-31 Oklo no divulgó el costo total de Aurora-INL O lo divulgó por encima de $8.000/kW, Y/O no firmó un PPA vinculante con precio para Ohio (Meta u otra contraparte grado de inversión). (límite 2027-12-31); El DOE no otorgó la autorización de arranque (startup authorization) de Aurora-ID al 2029-12-31. (límite 2029-12-31); Pérdida operativa GAAP FY2027 peor que −$450M (base ~−$370M, bull ~−$360M): el overhead se come la caja más rápido que cualquier escenario. (límite 2028-03-31)
- Checkpoint 12m: revenue $10M al 2027-12-31
- INVERTIBILIDAD [especulativa] · riesgo ingenieria · tracción 2/4
  · inflexión de valor: Divulgación del costo total de Aurora-INL + un PPA vinculante con precio para el campus de Meta en Ohio (convierte el marco de prepago en contrato). (~12m)
  · funded: Aurora-ID + planta de combustible financiados con caja propia ($3,1B) aun con 50% de sobrecosto sobre $7.000/kW. | estrés: Sin gap hasta el primer hito; el gap aparece en la flota: ~$3,5B externo hasta 2030 (consenso de quema $6,3-6,7B 2026-30).
  · qué exige el precio (cualitativo): Rendir 0%/año a 5 años exige equity 2031 ~$5,1B (~1,7x el patrimonio de la base); rendir 20% exige E[V] ≥$50,7 (el bull con certeza).
  · test de atraso: Si todo sale bien pero 2 años tarde (Aurora COD 2031): overhead + capex consumen ~$3,0B hasta 2031, la caja se agota hacia 2030-31 y hacen falta ~$1,0-1,5B de equity antes del primer ingreso de energía (+25-40% de acciones); no hay insolvencia (sin deuda) pero sí dilución forzada.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_nuclear' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 10% = tasa base mega_nuclear (5%, fila sin verificar) + traslado explicado · base 50% = tasa base mega_nuclear (5%, fila sin verificar) + traslado explicado · bear 40% = tasa base mega_nuclear (5%, fila sin verificar) + traslado explicado

### MP  [PASS]  (convicción analista 0.35)
- Negocio/posición: Único productor integrado mina→imán de escala en EE.UU. (Mountain Pass + Independence; 10X en construcción). Desde jul-2025 su renta depende del DoW: piso de NdPr de $110/kg hasta 2035 (el PPA es ~82% del Adj. EBITDA TTM: $119,0M de $145,5M) y offtake de 10X a costo + EBITDA garantizado ≥$140M/año [10-Q 3T26]. Con NdPr realizado ~$100/kg (3T26) y China ~$109,8/kg (14-dic-2026, Rare Earth Exchanges) el piso muerde: MP no captura premio ex-China y gana ~$34/kg en Materials (1S26, calculado del segmento). Lynas, el comparable occidental sin piso, cotiza ~24,8x EV/EBITDA LTM (agregador, vigencia no comprobada) contra ~54x de MP fully diluted; la oferta occidental responde (Lynas, USAR) y el Pentágono ya anticipa waivers; el recorrido de reinversión es enorme (>$1.250M en 10X) pero solo 10X tiene retorno asegurado.
- Valuación que exige el precio: Fully diluted ~228M acciones (notas en el dinero, preferida y warrant del DoW): market cap FD ~$9,09B, EV FD ~$7,87B → ~54x Adj. EBITDA TTM ($145,5M), ~19,7x ventas TTM ($399,5M), P/E ajustado ~250x TTM y ~40x sobre el EPS 2028 de consenso ($1,00); −48,1% desde el máximo de 52s. Con la estructura del base, rendir 0% a 4 años exige EBITDA 2030 ~$624M a 14x (~$485M a 18x) y rendir 15% exige ~$1.152M a 14x (~$896M a 18x): NdPr sostenido cerca del pico de 2022 + Independence llena + 10X pleno.
- Bull: NdPr benchmark ≥$140 (premio ex-China si China reactiva controles), Independence llena (3.000 t) y 10X a tiempo: Adj. EBITDA 2030 $741M, FCF acumulado −$220M sin emitir, salida 18x → ~$60,7/acción (+11%/año, debajo del hurdle).
- Bear: La tesis falla: imanes que no escalan, 10X con ramp técnico fallido (la garantía del DoW es proporcional a la capacidad DEMOSTRADA) y erosión política, con el piso vigente: Adj. EBITDA 2030 $140M (≈ el negocio de hoy), FCF acumulado −$1.451M, emisión de $400M y refinanciación de las notas → ~$3,4/acción (−92%).
- Falsador del analista: Operating income GAAP FY2028 (XBRL OperatingIncomeLoss del 10-K FY2028) menor a −$60M (base ~−$15M; bear ~−$110M; bull ~+$125M). (límite 2029-03-15)
- Red flags: dependencia_politica_publica[alta], dilucion[alta], funding[media], brecha_informativa[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [11.0–15.0] · mid-cycle ebitda $400M · pérdida permanente si: Si 10X no demuestra capacidad y el soporte del DoW se erosiona, ~$1.450M de caja se queman en activos de bajo retorno y el equity queda detrás de $1.040M de deuda + $436-580M de preferida senior (bear ~−92%; sin piso, ~−100%).
- Falsadores secundarios: Producción de NdPr FY2027 < 4.500 t (KPI del 10-K) O el management corre el comisionamiento de 10X a 2029 o después. (límite 2028-03-15); El DoW suspende, recorta o disputa los pagos del PPA o del offtake de 10X (apropiaciones/política). (límite 2027-12-31); EBITDA ajustado del segmento Magnetics FY2027 < $15M una vez agotado el precursor de GM. (límite 2028-03-15)
- Checkpoint 12m: revenue $585M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo ingenieria · tracción 3/4
  · inflexión de valor: Imanes vendibles a GM desde el 4T26 y a Apple desde 2S27; Dy/Tb separados desde fines de 2026; NdPr >5.000 t/año en 2027 (10X comisiona fines de 2028, fuera de 24m). (~12m)
  · funded: Caja+inversiones $1.337,9M cubren el plan base sin emitir (liquidez mínima ~$450M a fines de 2028); revolver $203M sin uso pero condicionado a covenants (caja ≥$500M hasta jun-2027, luego <4,0x). | estrés: Con 2 años de atraso o sobrecostos, gap de ~$300-500M en 2028-29 justo antes del vencimiento de las notas ($862,8M, mar-2030, en caja si la acción está < $21,74).
  · qué exige el precio (cualitativo): EBITDA 2030 ~$1.152M a 14x (~$896M a 18x) para 15%/año; ~$624M a 14x para 0%. Tasa base mega_proc_minerales ~15%; margin_expand_5y ~20%.
  · test de atraso: Dos años de atraso → EBITDA 2029-30 −$100M/año, FCF acumulado ~−$1.100M, liquidez mínima ~$240M antes del muro de las notas (mar-2030); valor ~$20,6/acción (−48%); se paga con dilución o deuda cara, no quiebra (el piso sostiene ~$140M de EBITDA).
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle ebitda $400M SUPERA el récord histórico $346M de la serie — no es normalización sino expansión (revisar)

### AXTI  [PASS]  (convicción analista 0.35)
- Negocio/posición: Fabricante de sustratos compuestos (InP ~74% del revenue 3T26, GaAs, Ge) con toda la producción en China vía Tongmei (~85,5%). Captura renta por ESCASEZ en un oligopolio de tres (Sumitomo/AXT ~80% juntos, JX ~10% [TrendForce jun-2026, vigencia no comprobada]): margen bruto 56% vs récord 37% por suba de precios del InP (10-Q 3T26), no por un moat de IP. La oferta responde fuerte (JX 7-10x a FY2030, Sumitomo ~3x a FY2028, AXT ~6x a 2027, entrantes chinos) y cada exportación requiere permiso del MOFCOM; el diferencial depende del sector y de la política más que de una ventaja propia demostrada (posición relativa vs Sumitomo no determinable).
- Valuación que exige el precio: EV real ~$1.535M (liquidez real $825,9M, no los $1.101,9M del pack): ~35x EBITDA TTM ($43,3M), ~10,5x el EBITDA run-rate atribuible del 4T26 (~$146M), 13,6x EPS consenso 2027; −75,8% desde el máximo. A 10x atribuible, el precio equivale a sostener ~$188M de EBITDA consolidado en 2029 (≈ el run-rate); rendir 15%/año exige ~$335M (≈1,9x el run-rate, ~16x el récord histórico).
- Bull: La escasez de InP dura hasta 2029: la demanda de IA óptica supera la capacidad de JX/Sumitomo, AXT logra permisos a EE.UU. y el 6" entra con margen. EBITDA consolidado 2029 $336M (atribuible $279M) a 12x → ~$63/acción.
- Bear: La tesis falla: la ola de oferta llega en 2028-29 a un mercado que creció menos y/o China endurece permisos; el precio del InP colapsa. EBITDA consolidado 2029 $17,6M (margen 8%) a 8x normalizado → ~$11,7/acción (−66%); el piso es la caja neta (~$10/acción).
- Falsador del analista: Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $120M (base ~$165M, bull ~$235M, bear ~$107M; run-rate 4T26 ~$164M anualizado). (límite 2028-03-31)
- Red flags: dependencia_politica_publica[alta], ciclo_margen_pico[alta], estructura_subsidiaria_china[alta], dilucion[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [8.0–10.0] · mid-cycle ebitda $120M · pérdida permanente si: La ola de capacidad de InP (JX/Sumitomo/chinos/AXT) normaliza el precio del sustrato y el EBITDA vuelve cerca de los márgenes históricos (8% vs 49% de hoy): el valor cae al piso de la caja neta (~$10-12/acción, −66%).
- Falsadores secundarios: Margen bruto GAAP < 40% en DOS trimestres consecutivos durante 2027 (56,0% en 3T26, guía >60% en 4T26). (límite 2027-12-31); El MOFCOM suspende/deniega permisos de exportación de InP o AXT retira/recorta su guía por permisos antes de fin de 2027. (límite 2027-12-31)
- Checkpoint 12m: revenue $450M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Resultados 4T26 + guía 2027 (margen bruto >60%) y duplicación de capacidad InP en 2027 (~2m)
  · funded: Totalmente fondeado con caja propia: liquidez $825,9M vs deuda $88,0M. | estrés: Sin brecha: con capex ~$350M en 3 años, reembolso máximo de anticipos ~$92M y deuda $88M quedan ≥$300M sin emitir.
  · qué exige el precio (cualitativo): A 10x atribuible, el precio exige ~$188M de EBITDA consolidado en 2029 (≈ run-rate); 15%/año exige ~$335M.
  · test de atraso: Si todo sale bien pero 2 años tarde, sobrevive holgado (≥$300M de liquidez remanente sin emitir), pero su capacidad llega junto con la ola de JX/Sumitomo y vende a precio normalizado: se pierde la ventana de renta de escasez.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle ebitda $120M SUPERA el récord histórico $21M de la serie — no es normalización sino expansión (revisar)

### ENS  [PASS]  (convicción analista 0.50)
- Negocio/posición: Fabricante de baterías industriales (plomo TPPL/VRLA y litio) y sistemas de energía en 3 segmentos: NIS (telecom/data center, FY26 $1,7B, margen op. ajustado ~8,8%), IMS (material handling, $1,7B, ~10,3%) y PPS (defensa, $358M, ~17,6%) [Investor Day jun-2026]. En data center el OEM del UPS captura la renta (Vertiv: margen op. 21%, 21,8x EV/EBITDA) y ENS se parece al par de batería GS Yuasa (margen 10,3%, 6,4x) [StockAnalysis 23-dic-2026]; su ventaja es escala, servicio y manufactura en EE.UU., que habilita el crédito 45X (~$180M/año, se extingue 2030-32). Riesgo de oferta: sustitución por litio; la respuesta propia (DataSafe Noir, planta Greenville re-escalada a defensa) es incipiente. Reinversión orgánica limitada: el capital vuelve vía recompras (~15% de acciones FY23-26), M&A (Ultralife) y la planta (~$500M netos).
- Valuación que exige el precio: Precio $133,09 (−45,5% desde $244,30); EV pack $5,28B, pro-forma Ultralife ~$5,6B. El EV/EBITDA titular 7,6x y el P/E forward ~10x incluyen el 45X; ex-45X el EBITDA core TTM es ~$483M → ~9,4x restando el VP del 45X remanente (~$730M), P/E core ~16x. A 9,5x de salida (mar-2030), rendir 12% exige EBITDA core FY30 ~$631M (+31% vs TTM); 8% exige ~$554M. E[V] $165,6 → CAGR ~7,0% a 3,25 años, debajo del hurdle core 12%.
- Bull: Data center y litio propio ganan, IMS se recupera y la mejora EnerGize lleva el margen core a 14,5% (marco de la gerencia); defensa (PPS+Ultralife) compone y el mercado re-ratea parcialmente a 11x. Valor ~$235/acción + ~$4 de dividendos.
- Bear: La tesis falla: el litio desplaza al plomo en UPS de data center, IMS no se recupera, el precio/mix revierte al margen de los peores años (10% ajustado ≈ FY22/FY24) y el 45X se recorta a la mitad desde FY28. Valor ~$87,6/acción (−31%), sin estrés de solvencia.
- Falsador del analista: Operating income GAAP del FY2028 (12 meses al 31-mar-2028) < $400M: el camino base (~$559M) y bull (~$590M) quedan descartados. (límite 2028-05-31)
- Red flags: dependencia_subsidio[alta], calidad_fcf[media], asignacion_capital[media], ejecucion_litio[media], brecha_informativa[media], reestructuracion_recurrente[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA core (ex-45X) mid-cycle [8.5–10.5] · mid-cycle ebitda $499M · pérdida permanente si: La sustitución por litio y la expiración/recorte del 45X dejan un fabricante de baterías de margen ~10% valuado a ~8,5x EBITDA core: ~$88/acción, sin recuperación porque el subsidio no vuelve.
- Falsadores secundarios: Beneficio IRC 45X reportado < $30M por trimestre en DOS trimestres consecutivos antes del 2029-03-31 (hoy $44-47M/trimestre). (límite 2029-03-31); Ventas orgánicas de NIS caen a/a dos trimestres seguidos Y la empresa atribuye la caída a sustitución por litio en data center. (límite 2027-12-31); EBITDA ajustado − beneficio 45X (definición de la empresa) del FY2028 < $490M (base ~$554M, bear ~$461M, TTM ~$513M). (límite 2028-05-31)
- Checkpoint 12m: revenue $4,155M al 2028-03-31
- INVERTIBILIDAD [core] · riesgo comercial · tracción 4/4
  · inflexión de valor: Continuidad de la mejora de margen core (EnerGize, cierres Monterrey/Tijuana ~$39M) y recuperación de IMS desde el 4T FY27/FY28, más el cierre e integración de Ultralife. (~15m)
  · funded: Autofinanciada: caja $275,5M + ~$798,3M de líneas comprometidas sin usar; FCF positivo; Ultralife y la planta se pagan con caja/flujo. | estrés: Sin gap: en el bear la deuda neta tope ~$700M (~1,4x) vs covenant 4,0x; el vencimiento de $300M de dic-2027 se cubre con el revolver (2030).
  · qué exige el precio (cualitativo): A 9,5x de salida, el precio rinde 12% si el EBITDA core FY30 llega a ~$631M (+31% vs TTM; consenso y mi base ~$589M); 8% con ~$554M.
  · test de atraso: Si todo sale bien pero 2 años tarde (EBITDA core FY30 ≈ $524M): valor ~$156, CAGR ~5,5%, sin estrés de liquidez.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado

### VST  [PASS]  (convicción analista 0.45)
- Negocio/posición: IPP integrado con retail (~48 GW tras Cogentrix: ~6,4 GW nucleares, ~30+ GW de gas, retail TXU como cobertura natural); captura dos rentas: ~5,3 GW nucleares contratados a 20 años con Meta/AWS/Amazon [10-Q 3T26; 8-K 2026-12-21] y una renta MERCHANT de gas/capacidad/retail cíclica y política, que es la que mueve el valor. Ventaja: escala, integración, M&A a ~$730/kW (muy bajo el costo de construir) y grado de inversión; EV/EBITDA 2027E de pares al 14-may-2026: CEG 12,5x, NRG 10,6x, Talen 8,8x, VST 8,5x [J.P. Morgan/FactSet en 8-K de Dominion; márgenes/ROIC de pares no verificados]. La respuesta de la DEMANDA es el riesgo: ERCOT retiró 11,2 GW de cargas grandes y la gobernadora electa de Texas promete moratoria a data centers [prensa dic-2026, vigencia no comprobada en filings].
- Valuación que exige el precio: A $148,90 el EV económico es ~$75.900M (deuda neta pro forma $25.401M tras Cogentrix y preferidas): 9,4x la guía 2027 ($8.100M), 10,3x el EBITDA ajustado TTM, P/E 2027 ~13,7x; −18,4% desde el máximo. Con salida 9,0x el precio equivale a un EBITDA FY2029 de ~$7.450M (debajo de la guía 2027); el hurdle core de 12% exige ~$9.600M sin ponderar el bear. E[V] ~$171,8 → CAGR del valor esperado ~4,9%/año (promedio ponderado de CAGR ~2,0%), bajo el hurdle.
- Bull: Se cumple el 'line of sight' de la gerencia: contratos nuevos (segunda mitad de Comanche Peak), Texas no congela la demanda y la capacidad PJM sigue cerca del techo: EBITDA FY2029 $10.200M a 10,0x → ~$260,7/acción (+20,5%/año).
- Bear: La tesis de demanda falla: moratoria texana, curva ERCOT baja, capacidad PJM reseteada desde 2029/30; EBITDA FY2029 ~$5.000M (piso 2022 de $3.115M + perímetro a precios de valle) a 8,0x → ~$55,6/acción (−63%), deuda neta/EBITDA 4,3x y pérdida del grado de inversión.
- Falsador del analista: Flujo de caja operativo GAAP FY2028 (XBRL NetCashProvidedByUsedInOperatingActivities del 10-K FY2028) menor a $4.800M (base ~$6.450M, bull ~$7.500M, bear ~$4.600M; TTM hoy $5.762M). (límite 2029-03-15)
- Red flags: dependencia_politica_publica[alta], precio_politico_capacidad[media], apalancamiento[media], brecha_informativa[media], calidad_datos_pack[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [8.0–10.0] · mid-cycle ebitda $7,000M · pérdida permanente si: Si la demanda texana se congela y la capacidad PJM se resetea, el EBITDA vuelve a ~$5.000M y el mercado lo paga 8x: −63% sin riesgo de solvencia (FCF positivo).
- Falsadores secundarios: Punto medio de la guía 2028 de Ongoing Ops Adjusted EBITDA < $7.600M (base $8.600M, bear $6.600M). (límite 2027-11-30); Texas sanciona en la sesión 2027 una moratoria legal a nuevas interconexiones de grandes cargas que exceda 2027 Y la curva forward ATC de ERCOT North 2028 cae ≥15% desde nov-2026. (límite 2027-06-30); Precio de liquidación RTO de la subasta de capacidad PJM 2029/30 < $175/MW-día. (límite 2027-12-31)
- Checkpoint 12m: revenue $22,500M al 2027-12-31
- INVERTIBILIDAD [core] · riesgo comercial · tracción 4/4
  · inflexión de valor: Guía 2028 (~nov-2027) y ley texana sobre grandes cargas (ene-may 2027); entregas a AWS en Comanche Peak y COD de Midland desde 4T27. (~11m)
  · funded: Autofinanciado por flujo: FCF 9M26 $2.011M cubre distribuciones; liquidez ~$4.400M (revolver $4.714M disponible). | estrés: Sin gap de equity: FCF positivo también en el bear; vencimientos ~$4.200M en 12 meses vs liquidez ~$4.400M + FCF ~$3.500M; covenant 5,50x solo con revolver >35% usado.
  · qué exige el precio (cualitativo): A 9x el precio descuenta EBITDA FY2029 ~$7.450M; el hurdle de 12% exige ~$9.600M (+8,9%/año desde la guía 2027) sin ponderar el bear.
  · test de atraso: Si las rampas se corren 2 años, el EBITDA 2029 queda en ~$8.100M → base ~$165 (CAGR ~3,5%); sin problema de solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable; respaldo de las probabilidades: bull 20% = juicio fundamentado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado; mid-cycle ebitda $7,000M SUPERA el récord histórico $5,924M de la serie — no es normalización sino expansión (revisar)

### WULF  [PASS]  (convicción analista 0.30)
- Negocio/posición: Ex-minero de bitcoin reconvertido en desarrollador/arrendador 'power-first' de data centers: controla tierra, interconexión y energía, construye y alquila a 10-20 años (el inquilino pone las GPUs), con margen NOI objetivo ~85%. Cartera contratada de 839 MW: Lake Mariner 438 MW (Core42 + Fluidstack con backstop de Google) y Justified/Hawesville 401 MW con Anthropic a 20 años, ~$27B de revenue contratado [10-Q 3T26 y 8-K de nov/dic-2026]. Es un negocio de spread entre yield-on-cost (~10%) y costo de capital (7,75-10,25%) con inquilinos no-IG; el poder de negociación lo tienen el inquilino y Google, que cobra el backstop con 73,6M de penny warrants y pagos CSA de hasta $656M.
- Valuación que exige el precio: Precio $9,92 (−66,8% desde $29,84). Con ~612M acciones diluidas y deuda neta ajustada $3,53B el EV económico es ~$9,6B (el pack da $8,6B): EV/revenue TTM ~50x, EV/revenue run-rate ($450M) ~21x, EV/EBITDA TTM negativo. El precio equivale a valuar SOLO lo contratado (EBITDA run-rate 2030 ~$1.181M, deuda neta ~$10,1B a fin de 2029) a ~14x (7% de yield, el cap rate de los shells de AWS vendidos a Blackstone), sin valor para el pipeline. Para rendir 15%/año a 3 años el E[V] tendría que ser ~$15,1 (el bull).
- Bull: Todo se entrega en fecha y Muskie 500 MW + la expansión de Lake Mariner (162 MW) se firman en 2027 y entran en renta a fin de 2029; EBITDA run-rate de salida $2.151M a 14x (yield ~7%) → ~$16,1/acción.
- Bear: La tesis falla por crédito del inquilino y costo de capital: Fluidstack deja de pagar a mediados de 2028, Google paga el termination fee (~$2,6B, cancela las notas de WULF Compute), Lake Mariner se re-alquila a NOI $400M, Hawesville llega 6 meses tarde con $500M de sobrecosto y Muskie no tiene inquilino; EBITDA $931M a 9x → ~$1,1/acción (−89%).
- Falsador del analista: Revenue FY2027 (XBRL revenue del 10-K FY2027) menor a $620M (base $740M; consenso ~$858M; run-rate de $450M en dic-2026). (límite 2028-03-15)
- Red flags: apalancamiento[alta], credito_del_inquilino[alta], dilucion[alta], partes_relacionadas[media], compromisos_sin_inquilino[media], construccion[media]
- Underwriting: arquetipo infra · métrica obligatoria cobertura del EV por el margen contratado (VP del NOI de los contratos en su plazo neto de capex pendiente / EV económico) [0.38–0.47] · pérdida permanente si: Un inquilino no-IG (Fluidstack) deja de pagar en un recorte del gasto en IA mientras la matriz absorbe sobrecostos de Hawesville y compromisos de Muskie: el equity se emite en el valle y la deuda (~$7-11B al 7,75-10,25%) se come un EV capitalizado a ~9x.
- Falsadores secundarios: Revenue FY2028 (XBRL revenue del 10-K FY2028) menor a $1.100M (base $1.410M; bear ~$760M). (límite 2029-03-15); Hawesville CB-1 sin inicio de renta de Anthropic al 2028-03-31 (objetivo 4T27). (límite 2028-03-31); Antes del 2028-06-30 WULF emite más de $1.500M de equity a precio promedio < $8, O las acciones básicas superan 700M. (límite 2028-06-30); Default de pago de Fluidstack o activación del backstop de Google en Lake Mariner. (límite 2028-12-31)
- Checkpoint 12m: revenue $740M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo ingenieria · tracción 4/4
  · inflexión de valor: CB-5 en renta (1T27) completa Lake Mariner (438 MW); luego Hawesville CB-1 en renta de Anthropic (4T27). (~3m)
  · funded: Lo contratado está financiado: Lake Mariner con las notas de WULF Compute (~97% del capex asegurado) y Hawesville con Raylan $5.250M + >$950M de equity ya comprometido; Muskie (~$4,4B por 300 MW) sin financiar. | estrés: Con 2 años de atraso en Hawesville: ~$1,1B de NOI perdido + ~$0,9B de interés a cargo de WULF → hueco ~$2B contra ~$1,0-1,5B de liquidez de la matriz (caja libre estimada + Abernathy + revolver sujeto a covenant).
  · qué exige el precio (cualitativo): El precio paga lo contratado a ~14x EBITDA a fin de 2029 sin valor para el pipeline; para 15%/año hace falta el bull (EBITDA $2,15B a 14x); tasa base de megaproyectos on-time y on-budget ~8%.
  · test de atraso: FALLA en Hawesville: 2 años de atraso dejan un hueco de ~$2B contra ~$1,0-1,5B de liquidez de la matriz, y Anthropic puede rescindir por atraso sin que rija el backstop; Lake Mariner aguanta.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado

### CARR  [PASS]  (convicción analista 0.40)
- Negocio/posición: Fabricante global de climatización (residencial/light commercial con ~un tercio del mercado residencial de EE.UU. según el CEO, Viessmann en Europa, HVAC comercial/chillers/CDUs, BMS, aftermarket y refrigeración de transporte); el moat es canal, marcas y escala, no tecnología. Data centers son ~$2B de ~$24B de ventas 2026 (~8%, ≥$3B en 2027 con un LTA de >$3B con mínimos de volumen): NO es un pure play del cuello dc_thermal. Evidencia en contra de la ventaja: margen de CSA ~19% en 2026 vs 23,2% en 9M25 por precio 'lower-than-expected' frente a aranceles/insumos, impairment de $3.100M en Viessmann (valor 23% bajo libro) y ROIC ~8,4% vs ~28% de Trane y Lennox (stockanalysis, 22-dic-2026). Comparables: TT 19,7x EV/EBITDA, JCI 20,9x, LII 12,0x; CARR se paga entre LII y TT. Sin gran recorrido de reinversión orgánica: devuelve el FCF vía recompras (~$2,9B en 2025, $1,1B en 9M26) y dividendo (~1,9%).
- Valuación que exige el precio: Precio $49,87 (−35% desde $76,76 de jun-2026): EV ajustado (con minoritarios y pasivo AFFF) $52,7B = 14,4x EBITDA ajustado TTM ($3.661M), 13,4x 2026E y 12,8x mi 2027; P/E 17,3x guía 2026 y 15,8x consenso 2027 ($3,15). Rendir el hurdle core de 12% exige EBITDA 2029 ~$5.164M a 12x (margen 18,4%, sobre el récord de 18,2%) o ~13x sobre el base; empatar 0% exige ~$3.400M (≈ el bear). La caída se explica en parte por márgenes (2T26 −10% en la semana; guía de ganancias plana en el 3T26); el −10% de la semana del 7-dic-2026 queda sin causa identificada.
- Bull: Data centers >$4B, residencial EE.UU. vuelve a ~9M unidades, CSE sube ≥100 pb/año y el precio vuelve a cubrir insumos desde 2028: ventas 2029 $29,5B y margen EBITDA récord 18% → EBITDA $5.310M a 13,5x → ~$79,86/acción.
- Bear: La tesis falla: digestión del capex de data centers en 2028-29, residencial sin recuperar y precio/costo negativo con aranceles; ventas 2029 $23,0B y margen EBITDA 14,8% (1 pp debajo del peor año homogéneo, 2023) → EBITDA $3.404M a 12x normalizado → ~$37,60/acción (−25%).
- Falsador del analista: Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $2.450M (base 2027 ~$2.650M; bear 2027 ~$2.335M; FY2025 real $2.172M, FY2024 $2.646M). Un nuevo impairment no-caja de CSE también lo dispararía: el PM debe leerlo como señal económica de Europa. (límite 2028-02-28)
- Red flags: compresion_margen_precio_costo[alta], impairment_europa[alta], litigios[media], apalancamiento[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [11.0–13.0] · mid-cycle ebitda $4,000M · pérdida permanente si: Si el poder de precio no cubre aranceles/insumos y el capex de data centers se digiere, el margen EBITDA cae debajo del peor año (14,8%) y el múltiplo converge al de Lennox sin su ROIC: de-rating permanente de ~25% aun sin riesgo de solvencia.
- Falsadores secundarios: Ventas de data centers 2027 < $2.500M (guía ≥$3.000M) Y margen del segmento CSA FY2027 < 18% (compuesto). (límite 2028-02-28); Margen operativo ajustado (no-GAAP, definición de la empresa) FY2027 < 14,0% (2026E ~14,6% con IEEPA; base 2027 ~14,6%; bear ~13,7%). (límite 2028-02-28)
- Checkpoint 12m: revenue $25,200M al 2027-12-31
- INVERTIBILIDAD [core] · riesgo escala · tracción 4/4
  · inflexión de valor: Guía 2027 (fines de ene-2027) y márgenes de CSA del 1T-2T27: confirma (o no) que los aumentos de precio cubren ~$800M de inflación de insumos mientras data centers pasa de ~$2B a ≥$3B. (~6m)
  · funded: Autofinanciada: FCF continuo TTM ~$2,24B (guía 2026 ~$2B), caja $1.354M, revolver $2.500M sin usar (vence dic-2029), BBB+/Baa1. | estrés: Sin gap: en el bear el FCF acumulado sigue positivo (~$4,8B); vencimientos 2027-29 ~$2,85B cubiertos con FCF + revolver; sin covenant financiero de mantenimiento.
  · qué exige el precio (cualitativo): Rendir 12%/año exige EBITDA 2029 ~$5.164M a 12x (margen 18,4%, sobre el récord de 18,2%) o ~13x sobre el base; la tasa base margin_expand_5y (~20%) dice que sostener expansión de margen es la excepción.
  · test de atraso: Si la recuperación de margen y el escalón de data centers llegan 2 años tarde, el EBITDA 2029 queda ~$4,0-4,1B → ~$50/acción con recompras: ~0%/año + ~2% de dividendo; sin riesgo de financiación, el costo es de oportunidad.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 52% = juicio fundamentado · bear 28% = juicio fundamentado

### IESC  [PASS]  (convicción analista 0.38)
- Negocio/posición: Contratista eléctrico/tecnológico y fabricante de equipos a medida (gabinetes de generadores, bus duct) para data centers, más Residential en contracción y, desde el 5-oct-2026, DBM Global (acero estructural, ventas TTM $1.636M, margen operativo ~6,6%) [10-K FY2026; 8-K/A 17-dic-2026]. Captura una renta de escasez de mano de obra calificada y capacidad de fabricación, no de propiedad intelectual: ventaja real pero cíclica, con la oferta respondiendo (el propio IES compró Gulf Island, WHF y DBM). Margen operativo 13,5% en FY26, intermedio entre EMCOR (9,9%) y Comfort/Sterling (16,8%/18,6%) [stockanalysis, 23-dic-2026]; IES no desglosa cuánto es data center (~70% por inferencia) ni su exposición a Texas, así que no se puede determinar la posición relativa con precisión. Reinvierte con ROIC alto (~45-50%) bajo un controlante (Tontine ~52%).
- Valuación que exige el precio: A $174,91 (−57% desde $408 de ago-2026, caída sectorial tras la moratoria prometida en Texas) el EV económico es ~$7.021M: ~8,75x el EBITDA pro forma TTM (~$802M) y ~8,5x mi base FY27; P/E 15,4x el EPS ajustado FY26 y 14,4x el consenso FY27. Para rendir 8%/año a 3 años hace falta sostener ~$771M de EBITDA a 10x; para 15% hacen falta ~$943M en FY29. El precio descuenta EBITDA plano, no crecimiento.
- Bull: El build-out de data centers sigue fuerte, la moratoria de Texas queda acotada a aprobaciones nuevas y DBM aporta escala; el margen EBITDA se sostiene ~12,8% con ventas $8.600M en FY29 → EBITDA $1.100M a 12x = $370/acción.
- Bear: La tesis falla: moratorias estatales y digestión del capex de IA bajan ~40% los segmentos de data center y DBM vuelve a su escala de FY2024; con contratos a precio fijo el margen EBITDA vuelve al 7,5% (peor año del mix actual, FY23 8,0%) → EBITDA FY29 $345M a 9x = $94,6/acción (−46%), sin riesgo de solvencia porque el FCF sigue positivo.
- Falsador del analista: Resultado operativo GAAP del FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $600M. Mi base FY27 da ~$695M y mi bear ~$545M; el FY26 sin DBM fue $605,7M → con DBM sumada, quedar debajo de $600M descarta el camino base. (límite 2027-11-30)
- Red flags: regulatorio[alta], margen_de_pico[alta], backlog_no_exigible[media], accionista_controlante[media], calidad_de_resultados[media], datos_pack[alta]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [8.0–11.0] · mid-cycle ebitda $620M · pérdida permanente si: La moratoria y la digestión del capex de IA dejan a IES con capacidad recién comprada (DBM, plantas) y contratos a precio fijo en un mercado con exceso de oferta: el margen vuelve al 7-8% (o al 3,7% de FY22) y el múltiplo no se recupera, −46% a −73% sin riesgo de solvencia.
- Falsadores secundarios: La moratoria de Texas alcanza proyectos ya permitidos o en construcción O el RPO consolidado del 10-Q de jun-2027 queda debajo de $4.500M (cancelaciones de data center) (límite 2027-08-15); Margen EBITDA proxy de dos trimestres consecutivos de FY27 debajo de 9% (camino bear) (límite 2027-11-30)
- Checkpoint 12m: revenue $6,850M al 2027-09-30
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: 10-Q del 1T FY2027 (feb-2027): primer trimestre con DBM, RPO consolidado y comentario sobre Texas; en paralelo, el alcance real de la moratoria cuando asuma la gobernadora (ene-2027). (~2m)
  · funded: Autofinanciada: FCF operativo FY26 $353M (ajustado por compras de valores) y ~$288M disponibles en el revolver, con covenants de apalancamiento ≤3,0x holgados (~0,5x). | estrés: Sin gap: en el bear (EBITDA FY29 $345M) la deuda bruta de ~$400M da ~1,2x y el FCF sigue positivo porque el working capital se libera; riesgo de borde = cambio de control si vende Tontine.
  · qué exige el precio (cualitativo): Rendir 8%/año exige sostener ~$771M de EBITDA a 10x (≈ el pro forma TTM); 15%/año exige ~$943M en FY29 (+18%, margen ~12,9%), por encima de la tasa base de márgenes récord sostenidos.
  · test de atraso: Si la demanda se pausa en 2027-28 y vuelve en 2029+, el EBITDA FY29 sería ~$650M → valor ~$184 (~2%/año); sin problema de liquidez, el costo es retorno, no solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado

### EXE  [PASS]  (convicción analista 0.35)
- Negocio/posición: Mayor productor de gas de EE.UU. (7,54 Bcfe/d en 3T26, 92% gas; Haynesville + Appalachia) [10-Q 3T26]; tomador de precio que gana el spread entre HH − ~$0,20 y un costo caja de ~$1,40/Mcfe (GP&T $0,98 en alza, sin midstream propio). Ventaja = escala, inventario (25,9 Tcfe probadas, ~9,5 años R/P, 10-K FY25), Haynesville cerca del LNG del Golfo, grado inversión y marketing (Twin Eagle, sep-2026); NO es el de menor costo: breakeven ~$2,80 con dividendo vs EQT <$2 [Finviz/Enverus, oct-2026, definiciones distintas]. La oferta responde: EIA ve producción 118,7 Bcf/d en 2027 vs LNG 19,2 Bcf/d → HH 2027 $2,91; ~80% del resultado es el precio del gas (sector), no la empresa.
- Valuación que exige el precio: EV corregido $23.555M (el pack infla $875M con deuda corriente ya pagada) = 4,06x Adj. EBITDAX TTM y ~5,0x EBITDAX 2027 base; P/E 2027 base ~15,8x; −28,7% desde el máximo, en línea con EQT/AR/CNX por la caída de 29% del forward Cal-27. Para 15%/año en precio a 3 años hace falta EBITDAX 2029 ~$6.140M ⇒ HH ~$3,65-3,70 sostenido (≈ el strip largo); con el dividendo de 2,8% alcanza HH ~$3,50.
- Bull: La ola LNG + demanda eléctrica aprieta el mercado: HH $4,10-4,40 en 2028-29, volumen a 8,1 Bcfe/d y marketing $600M → EBITDAX 2029 $8.701M; a 4,5x (múltiplo comprimido de precio alto) ≈ $181/acción.
- Bear: Sobreoferta: HH vuelve al valle real de 2 años (2023-24 $2,36) en 2028-29; volumen 7,0 Bcfe/d y costo unitario sube por $8.940M de compromisos GP&T fijos → EBITDAX 2029 $2.038M; deuda neta $6.196M (revolver, sin emisión); a 6,0x ≈ $26/acción (−68%).
- Falsador del analista: Si el flujo operativo (OCF) FY2027 es < $3.800M, la normalización del gas no ocurre y el bear se materializa (base ≈$4.330M, bull ≈$5.030M, bear ≈$3.490M; hoy OCF FY2025 $4.575M). (límite 2028-03-15)
- Red flags: dato_pack_desactualizado[alta], apalancamiento_operativo[media], rotacion_management[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDAX mid-cycle (HH $3,26 = promedio EIA 2017-2025) [4.5–5.5] · mid-cycle ebitda $4,890M · pérdida permanente si: Gas en el valle real ($2,3-2,4) dos años con costos de transporte fijos: el EBITDAX cae a ~$2.000M, la deuda neta sube a ~$6.200M y el equity vale ~$26/acción.
- Falsadores secundarios: Forward NYMEX Cal-2028 < $3,00 al 2027-09-30 Y deuda neta > $5.500M (el valle se extiende y el balance lo absorbe) (límite 2027-09-30); EBITDA de marketing ajustado FY2027 < $250M (la tesis integrada/Twin Eagle no aporta; guía FY26 $230M, meta $500M en 2028) (límite 2028-03-15)
- Checkpoint 12m: ebitda $4,050M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Normalización del gas hacia el strip largo ($3,55-3,64) con la entrada de nueva capacidad LNG + marketing (Twin Eagle) hacia $500M en 2028; se mide en precio realizado/OCF trimestral. (~18m)
  · funded: Autofinanciada a HH ≳$2,8: FCF FY25 $1.839M, 9m26 $2.377M; sin vencimientos hasta 2029. | estrés: Bear (HH $2,3-2,4 en 2028-29): necesidad ~$1.500M a fin de 2029 cubierta con revolver ($3.100M disponibles, covenant deuda/cap ≤65% vs ~19% hoy); sin emisión de acciones.
  · qué exige el precio (cualitativo): 15%/año en precio exige EBITDAX 2029 ~$6.140M ⇒ HH ~$3,65-3,70 sostenido a 5,0x; con dividendo, HH ~$3,50.
  · test de atraso: Si HH se queda en ~$2,95 hasta 2029: FCF ~$600M/año ≈ dividendo, deuda neta plana ~$3.500M (~0,9x), valor 2029 ~$72/acción (−12% en precio, ~−3% total); cuesta retorno, no solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable; respaldo de las probabilidades: bull 20% = juicio fundamentado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado

### CRDO  [PASS]  (convicción analista 0.35)
- Negocio/posición: Fabless de conectividad para data centers de IA: vende el cable AEC completo con su DSP/SerDes (>90% del aumento de revenue del 2T27), más retimers, IP y ópticos (DustPhotonics). Ventaja de costo (n-1 node) + confiabilidad; ~93-99% del mercado AEC según MaxLinear [prensa oct-2026, vigencia no comprobada] y márgenes de dueño de IP (MB non-GAAP 67,6%, op. non-GAAP 48,6% [EX-99.1 2T27]). Desde ~95% de cuota solo puede perder: entran MaxLinear, Marvell(+Lumentum) y AEC desagregados (Cisco), y un cliente final es ~51% del revenue (xAI). Reinvierte en working capital y M&A óptico, no devuelve capital.
- Valuación que exige el precio: EV $18,2B: 28,5x EBITDA GAAP TTM ($639M) pero ~14,6x NTM y P/E ~11,6x NTM non-GAAP (~10x el consenso FY28), −67% desde el máximo de jun-2026 con el revenue subiendo (compresión de múltiplo). A 14x, rendir 0%/año exige EBITDA GAAP FY2030 ~$1,1-1,2B (quedarse en el run-rate del 4T27) y el hurdle 15% exige ~$1.865M (≈ revenue $4,8B): el precio descuenta que no crece después de FY27.
- Bull: 1.6T AEC, ZF optics y OmniConnect llegan a las metas del management: revenue FY30 $6.800M, EBITDA GAAP $2.842M, 16x ⇒ $254,30/acción.
- Bear: Digiere el cliente dominante, los AEC desagregados toman el 1.6T y gira el capex de IA: revenue FY30 $1.700M, MB 58%, EBITDA GAAP $250M, 15x ⇒ $33,39 (−67%), sin riesgo de solvencia.
- Falsador del analista: Revenue FY2028 (XBRL Revenues del 10-K FY2028, ejercicio a abr-2028) menor a $3.000M: el base exige $3.700M, el bull $4.300M, el bear $2.400M; consenso FY28 ~$4.000M. (límite 2028-06-30)
- Red flags: concentracion_clientes[alta], competencia[alta], margen_inventario[media], dilucion_sbc[media], m_and_a[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA GAAP mid-cycle (neto de SBC) [13.0–15.0] · mid-cycle ebitda $1,100M · pérdida permanente si: Si el cliente dominante digiere y el AEC 1.6T se comoditiza con chips de terceros, el revenue vuelve a ~$1,7B con margen operativo ~8% y SBC rígido: −67% sin riesgo de solvencia, con dilución.
- Falsadores secundarios: Margen bruto GAAP < 58% en DOS trimestres consecutivos (63,9% hoy, guía 62-64%; 58% = el peor año real FY23): el precio del AEC/ópticos se comoditizó aunque las ventas aguanten. (límite 2028-04-30); Revenue trimestral cae t/t DOS trimestres seguidos Y el cliente final mayor sigue >40% del revenue (digestión del cliente dominante). (límite 2027-12-31)
- Checkpoint 12m: revenue $3,260M al 2027-10-30
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 4/4
  · inflexión de valor: Arranque del AEC 1.6T ('begin late in fiscal 2027, with a meaningful ramp in fiscal 2028') y escala de ZF optics/SiPho visibles en el 4T27-1T28. (~9m)
  · funded: Financiado: liquidez $872,6M + FCF positivo (TTM $522M), sin deuda; no requiere capital para el hito. | estrés: Sin gap: aun en el bear el FCF acumulado es +$2.680M; compras comprometidas $302M cubiertas ~2,9x por la liquidez. No hay revolver ni ATM vigente.
  · qué exige el precio (cualitativo): A 14x EBITDA GAAP, 0%/año exige EBITDA FY2030 ~$1,1-1,2B (run-rate 4T27 sin crecer) y 15%/año exige ~$1.865M (revenue ~$4,8B, ~25% de CAGR desde FY27; solo ~22% de las empresas sostiene ≥20% tres años según gr_sales_20_3y).
  · test de atraso: Si todo sale 2 años tarde, el EBITDA FY2030 queda en ~$1.433M y la caja ~$3,8B ⇒ ~$115/acción, ~4,6%/año; sin riesgo de financiación, el costo es retorno y dilución.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 35% = juicio fundamentado; mid-cycle ebitda $1,100M SUPERA el récord histórico $480M de la serie — no es normalización sino expansión (revisar)

### ICHR  [REVIEW]  (convicción analista 0.40)
- Negocio/posición: Integrador de subsistemas WFE de bajo margen (Lam/AMAT); comparable UCTT; mix propietario en marcha
- Valuación que exige el precio: EV $1.14B ~0.92x ventas FY26; para 15%/a exige EBITDA terminal ~$161M a 11x
- Bull: Upcycle estructural + mix propietario a GM 18%
- Bear: Giro WFE post-2028 + reversion de margen (valle 2023-24)
- Falsador del analista: GM non-GAAP < 14% en dos trimestres consecutivos (16% hoy) (límite 2027-11-30)
- Red flags: ninguna
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [8.0–12.0] · mid-cycle ebitda $150M · pérdida permanente si: Giro WFE post-2028 + reversion de margen a 11-12% (valle 2023-24) -> EBITDA ~$45M
- Falsadores secundarios: revenue FY2027 < $1.450M Y GM < 15% (límite 2028-02-28)
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 3/4
  · inflexión de valor: Durabilidad del mix de contenido propietario (margen) (~12m)
  · funded: Caja $213.5M + revolver $100M sin usar cubren ~3a de quema | estrés: Sin gap de solvencia; costo = dilucion/deuda (ATM agotado)
  · qué exige el precio (cualitativo): EBITDA terminal ~$161M a 11x para 15%/a
  · test de atraso: Aguanta ~3a de atraso con caja+revolver; costo dilucion/deuda, no quiebra
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c1: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable; mid-cycle ebitda $150M SUPERA el récord histórico $121M de la serie — no es normalización sino expansión (revisar)

### GNRC  [PASS]  (convicción analista 0.45)
- Negocio/posición: Líder en generadores standby residenciales (Adj. EBITDA 27% en 3T26, penetración ~6,75% en EE.UU.) que entra a data centers como integrador de gensets de 2,25-3,25 MW con motor de terceros (Baudouin M55) en un mercado restringido en oferta [10-Q 3T26; StorageReview, vigencia no comprobada]. Captura volumen mientras los incumbentes (Caterpillar, Cummins, Rolls-Royce/mtu, Kohler) están vendidos, pero no controla el motor: el C&I corre a 12,5% de margen y la guía de margen bruto 4T26 (37-38%) cae por mix — el data center diluye. Posición relativa en cuota no determinable con datos públicos; reinversión = triplicar capacidad (~$4.000M/año de ventas DC en 2S27) + M&A ($346M en 2026), con ROIC incremental desconocido.
- Valuación que exige el precio: EV $14.008M (deuda de balance $1.333,6M; el pack omite $118M): 15,1x Adj. EBITDA TTM ($925M, 16,6x sin reintegros de aranceles), 11,1x el base 2027 ($1.260M); P/E ajustado TTM 25,0x, GAAP 43,8x, consenso 2027 15,7x; −25,3% desde el máximo. Para 12%/año a 3 años exige Adj. EBITDA 2029 ≈ $1.462M a 12x (15%: ≈ $1.591M) vs mi base $1.503M: el precio ya descuenta aproximadamente el base sin probabilidad de bear.
- Bull: El data center escala hasta la capacidad (~$4.200M en 2029) con el programa de Amazon de hasta $8.000M y más hyperscalers, el C&I sube a 17% de margen y el mercado le paga 14x: Adj. EBITDA 2029 $1.844M, $450/acción.
- Bear: La tesis falla: digestión del capex de hyperscalers con cancelaciones (DC cae a $1.000M en 2029), el precio por MW cae y el Residencial vuelve a pocos apagones; ventas ex-DC como FY2023/FY2025 y margen 14,7% bajo el peor real (17% FY25), valuado a 11,5x = valle real de dic-25: $143/acción (−35,6%).
- Falsador del analista: Si las ventas FY2027 (10-K) son menores a $6.100M, la rampa de data center 2027 no llegó a ~$1.700M y el camino base/bull queda descartado. (límite 2028-02-29)
- Red flags: concentracion_proveedor[media], riesgo_contractual[media], calidad_ebitda[media], litigios_regulatorio[baja], brecha_informativa[media], dato_pack[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [11.0–13.0] · mid-cycle ebitda $1,190M · pérdida permanente si: Digestión del capex de hyperscalers + residencial de pocos apagones: Adj. EBITDA vuelve a ~$740M y el múltiplo al valle real 11,5x → $143 (−36%), sin riesgo de solvencia.
- Falsadores secundarios: Margen Adj. EBITDA del segmento C&I FY2027 < 13,0% (nota de segmentos del 10-K): el data center escala dilutivo y la captura de valor del integrador falla. (límite 2028-02-29); La empresa informa backlog de data center < $3.000M en cualquier actualización trimestral antes de 2027-12-31 O divulga cancelación/aplazamiento material de volúmenes de Amazon u otro hyperscaler. (límite 2027-12-31)
- Checkpoint 12m: revenue $6,750M al 2027-12-31
- INVERTIBILIDAD [core] · riesgo escala · tracción 3/4
  · inflexión de valor: Ventas de data center 2027 >$2.000M con margen C&I ≥15% (10-Q 2027 y 10-K FY27). (~14m)
  · funded: 100% interna: FCF ~$450M en 2026 y revolver $994M sin uso; liquidez $1.387,8M. | estrés: Sin gap: con EBITDA $650M el apalancamiento sería ~2x vs covenant 3,75x; vencimientos 2027-29 $116M.
  · qué exige el precio (cualitativo): Adj. EBITDA 2029 ≈ $1.462M a 12x para 12%/año (≈ $1.591M para 15%), ventas ~CAGR 18% 2026-29: tasa base gr_sales_20_3y ~22% para ≥20%.
  · test de atraso: Si la rampa se atrasa 2 años, Residencial + C&I legado generan FCF $250-400M/año, covenants ≤~2x; el valor 2029 cae a ~$230-250 (retorno ~1-4%/año), sin riesgo de solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle ebitda $1,190M SUPERA el récord histórico $813M de la serie — no es normalización sino expansión (revisar)

### WOLF  [PASS]  (convicción analista 0.30)
- Negocio/posición: Único productor integrado 'cristal a chip' de SiC de escala en EE.UU. (Materials 25% / Power 75% del revenue 1T FY27), emergido de un Chapter 11 en sep-2025 [10-Q 1T FY27]. La renta del cuello se evaporó: sobrecapacidad del sector (~50% de utilización upstream hasta 2027-28, Yole dic-2025) y guerra de precios de sustratos chinos (Materials −41% interanual); dos clientes = 38% del revenue [10-K FY2026]. El costo fijo está construido para >$2.000M de ventas operando a ~$623M TTM: margen bruto GAAP −22% y EBITDA proxy negativo los 8 años de la serie; la tesis depende de que el SECTOR se recupere más que de una ventaja propia demostrada.
- Valuación que exige el precio: Con los convertibles en el dinero son ~120-124M acciones económicas (no 53,6M): EV económico ~$2,47B ≈ 4,0x ventas TTM con EBITDA negativo, casi el EV del plan de reorganización ($2,6B). Rendir 0% a 5 años exige ventas FY2031 ~$1.670M con 15% de margen a 12x; el hurdle de 20% exige ~$2.000M con margen ~27-28% a 15x (mi bull). EV/EBITDA y P/E no significativos; −66,6% desde el máximo de $80,82.
- Bull: IA/800V + SiC de 300mm para packaging de HBM con Micron + Project del OSC + cuota 'made in USA': ventas FY2031 $2.000M con 28% de margen EBITDA, salida 4,2x ventas (15x EBITDA) → ~$60,5/acción (+17,5%/año, debajo del hurdle de 20%).
- Bear: La tesis falla: sobrecapacidad y precios chinos persisten, VE débil, IA/Micron son nichos; ventas planas ~$700M con EBITDA negativo, FCF acumulado −$839M, emisión de $250M en FY2030 y muro de $1.136M en 2031 sin conversiones → ~$2,3/acción (−91%), ≈ cero con una segunda reestructuración.
- Falsador del analista: Gross profit GAAP FY2028 (XBRL GrossProfit del 10-K FY2028) menor a $0 (base ~+$41M; bear ~−$39M; bull ~+$121M). (límite 2028-08-31)
- Red flags: dilucion[alta], deuda_vencimientos[alta], competencia_precios[alta], dependencia_politica_publica[media], concentracion_clientes[media], brecha_informativa[media]
- Underwriting: arquetipo pre_revenue · métrica obligatoria funding_gap [310000000.0–840000000.0] · pérdida permanente si: Si el margen bruto no se vuelve positivo antes de 2029, la quema (~$840M acumulados en el bear) agota la caja y el muro de $1.136M de 2031 fuerza una segunda reestructuración con el común cerca de cero.
- Falsadores secundarios: Revenue FY2028 < $700M Y Adj. EBITDA FY2028 < −$100M (el turnaround no llegó ni en ventas ni en costos). (límite 2028-08-31); Sin definitive agreements del OSC al 2027-12-31, o el OSC exige equitizar los convertibles con dilución adicional material. (límite 2027-12-31); Micron rescinde los subarriendos o el JDA, o no se confirman el cierre de la colocación y el rescate de las notas senior. (límite 2027-03-31)
- Checkpoint 12m: revenue $670M al 2027-06-27
- INVERTIBILIDAD [especulativa] · riesgo escala · tracción 3/4
  · inflexión de valor: Margen bruto non-GAAP ≥0 en el 2T FY27 (guía) y Adj. EBITDA trimestral ≥0 en algún trimestre de FY2028; definitive agreements del OSC en 2027. (~18m)
  · funded: Liquidez pro forma ~$746M + $196,6M de AMIC por cobrar cubren la quema del base hasta el breakeven de caja (~$310M) sin emitir. | estrés: En el bear la quema acumulada (~$840M) agota la caja hacia FY2030: emisión ~$250M y muro de $1.136M en 2031.
  · qué exige el precio (cualitativo): Rendir 0% a 5 años exige ventas FY2031 ~$1.670M con 15% de margen a 12x; el hurdle de 20% exige ~$2.000M con ~28% de margen a 15x (≈ el bull). Tasas base: gr_sales_20_5y ~12%, margin_expand_5y ~20%.
  · test de atraso: Base corrido 2 años: FY2031 con ventas ~$880M y EBITDA ~$70M; quema ~$484M (liquidez mínima ~$460M, alcanza), pero el muro de 2031 sin conversiones exige refinanciar ~$680-1.136M → ~$9/acción (−65%).
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 45% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · bear 40% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado

### IREN  [PASS]  (convicción analista 0.28)
- Negocio/posición: Ex-minero de bitcoin reconvertido en AI Cloud verticalmente integrado: dueño de potencia (~5GW asegurados), data centers Y GPUs; cobra $10-22M por MW-año (Microsoft ~$9,7M/MW implícito; contratos de 3 años >$20M/MW según el FY26) contra el modelo de colocation de CIFR/WULF/HUT/CORZ, a cambio de asumir el riesgo de GPU (vida contable 5 años) y de recontratación. Backlog $20,3B (RPO $6.347M + leases $13.957M; ~2/3 IG): Microsoft ~$9,7B/5 años, NVIDIA ~$3,4B, $2,8B con desarrolladores de IA y un frontier lab [10-K FY26 y 10-Q 1T FY27, nov-2026]. Comparable directo CoreWeave (margen Adj EBITDA ~58% según prensa, Invezz sep-2026, vigencia no comprobada); el límite del crecimiento no es la demanda declarada sino el costo y acceso al capital (GPU financing al 9-9,5%, 3 clientes = 70% del revenue).
- Valuación que exige el precio: EV corregido ~$9,76B (el pack da $12,19B porque excluye la caja restringida y la caja del ATM de octubre); −80,6% desde el máximo de $70,71 y −66% desde $40,88 (30-sep). EV/revenue TTM ~14x, EV/revenue NTM ~2,7x (consenso FY27 $2,32B / FY28 $7,24B), EV/Adj EBITDA NTM base ~6,4x. Para rendir 20%/año a 3 años hace falta ~$5,0B de Adj EBITDA en CY2029 a 6x (≈0,6GW IT a ~$13M/MW), el doble de la capacidad hoy financiada; lo ya financiado ('funded-only', 0,3GW) vale ~$9/acción.
- Bull: Ejecuta 0,8GW IT a mediados de 2028 con precios ~$19M/MW y prepagos que cubren ~50% del capex de GPU; revenue run-rate CY2029 $12,4B y Adj EBITDA $8,18B a 7,5x → ~$81/acción con convertibles y derechos de NVIDIA resueltos.
- Bear: La tesis falla por financiación + demanda: el ARR de $4B llega a mitad de 2027, el sector se enfría, la expansión se cancela (cargos de la orden Dell) y el equity se emite en el valle; queda 0,4GW con $2,6B de Adj EBITDA a 5x → ~$2,3/acción (−83%).
- Falsador del analista: Revenue FY2027 (jul-2026→jun-2027, XBRL Revenues del 10-K FY2027) menor a $1.600M (base $1.978M; consenso $2,32B; bear ~$1.430M; el 1T ya aportó $228M). (límite 2027-09-15)
- Red flags: quema_real_fuera_del_pack[alta], financiacion_no_comprometida[alta], dilucion[alta], compensacion_gobierno[media], concentracion_y_entrega[media]
- Underwriting: arquetipo infra · métrica obligatoria cobertura del EV con contratos IG (valor presente del margen contratado IG neto de capex pendiente / EV) [0.45–0.85] · pérdida permanente si: La expansión comprometida ($18,9B de compromisos, $6B sin financiar) se fondea con equity en el valle y deuda al 9-11% mientras el sector se enfría: el equity existente se diluye >2x y la deuda neta (~$10,5B) se come un EV de ~$13B (0,4GW a 5x).
- Falsadores secundarios: Microsoft NO acepta los tres Horizon 2-4 antes del 2027-04-30 (fin de los períodos de gracia 'al comienzo del 2T CY2027'), o ejerce créditos/terminación sobre un tramo. (límite 2027-04-30); Antes del 2027-06-30 IREN emite más de $2.500M de equity a precio promedio < $12, O el conteo de acciones supera 600M, O deja vencer el cupo de GPU Financing 2.0 sin reemplazo con más de $1.000M sin girar. (límite 2027-06-30); Margen bruto del segmento AI Cloud (definición de la empresa) menor a 75% en DOS trimestres consecutivos (86% hoy). (límite 2027-12-31)
- Checkpoint 12m: revenue $3,600M al 2027-12-31
- INVERTIBILIDAD [especulativa] · riesgo escala · tracción 3/4
  · inflexión de valor: ARR operativo >$4B (Horizon 2-4 aceptados + B300 comisionados) en ene-feb 2027 → revenue del 4T FY27 de ~$0,85-1,0B. (~6m)
  · funded: El programa de 0,3GW está cubierto por $9B de caja, financiación comprometida y prepagos (sujeto a condiciones precedentes y a la disponibilidad de GPU 2.0 hasta el 31-dic-2026). | estrés: Con 2 años de atraso: fuentes ~$11,3B (caja+restringida $5,8B, comprometido sin girar $3,2B, ATM ~$2,3B) contra usos ~$17-18B (compromisos, intereses, amortizaciones) → hueco ~$6-7B.
  · qué exige el precio (cualitativo): ~$5,0B de Adj EBITDA en CY2029 a 6x para rendir 20%/año (≈0,6GW IT a ~$13M/MW); tasa base de megaproyectos on-time y on-budget ~8%.
  · test de atraso: FALLA: 2 años de atraso dejan un hueco de ~$6-7B que solo se cierra con cancelaciones con cargos, deuda cara, dilución >50% o reestructuración de las convertibles no garantizadas ($6,75B).
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea

### KLIC  [PASS]  (convicción analista 0.40)
- Negocio/posición: Líder histórico en wire bonding (ball bonding 64,9% de las ventas FY26) con consumibles/aftermarket cautivos (APS 12,8%) y una pata de packaging avanzado (Advanced Solutions 9,5%: TCB sin fundente) que todavía pierde dinero (−$38,4M operativos); comparable directo ASMPT (0522.HK) [10-K FY26]. El +81% de FY26 vino del wire bonding para 'capacity expansion in certain regions': 56,3% de las ventas a clientes con sede en China y dos clientes chinos = 29,6% [10-K, nov-2026], contra un mercado de equipos A&P que creció +25,8% [SEMI, dic-2026] → mayor sensibilidad al ciclo chino, no cuota estructural demostrada. El margen bruto de 48% muestra poder de precio; el modelo es asset-light (capex $21,8M) con poco recorrido de reinversión fuera de Advanced Solutions, y el capital vuelve vía dividendo (~1,5%) y recompras oportunistas.
- Valuación que exige el precio: A $56,30 (−58,5% desde $135,80), EV $2.460M (caja + ST reales $517,0M, no los $574,2M del pack): EV/EBITDA TTM 10,8x, run-rate 4T 6,7x, NTM consenso ~5,0x; P/E GAAP TTM 16,5x y forward 7,9x (ASMPT 13,5x forward). El precio equivale a un EBITDA de mitad de ciclo de ~$150-160M a 12x en FY2029 con la caja del boom. Para el hurdle del 15%/año a 3 años hace falta un EBITDA FY29 de ~$292M a 12x (1,8x el mid-cycle; 60% del récord de $491M), es decir, que el ciclo no revierta, cosa que no pasó en ninguno de los 3 ciclos desde 2010.
- Bull: Advanced Solutions (TCB sin fundente, vertical wire para DRAM, híbrido) se vuelve una segunda pata y la demanda de IA sostiene el wire bonding: ventas FY29 ~$1.750M sin corrección cíclica, en línea con SEMI (A&P en récord hasta 2028).
- Bear: El boom FY26-27 fue una ampliación de capacidad china adelantada (dos clientes = 30% de las ventas), Advanced Solutions no escala y FY29 vuelve al valle real (ventas $750M, −55% desde el pico como FY22→FY25).
- Falsador del analista: Ingresos trimestrales de K&S < $330M en cualquier trimestre que cierre en 2027 (hoy 4T26 $410,3M, guía 1T27 $410M ± $20M), mientras SEMI proyecta que el mercado de equipos de ensamblado y packaging crece +25,0% en 2027. (límite 2028-02-15)
- Red flags: concentracion_clientes[alta], pico_ciclico[alta], conversion_caja[media], segmento_con_perdida[media], export_controls[media], brecha_informativa[media], gestion_nueva[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [11.0–13.0] · mid-cycle ebitda $160M · pérdida permanente si: El wire bonding chino revierte al valle (ventas −55%) con Advanced Solutions sin escalar: el precio vuelve a la valuación real del valle (~1,2x ventas, ~$29) y la pérdida queda amortiguada solo por la caja neta.
- Falsadores secundarios: Margen bruto GAAP < 45% en DOS trimestres consecutivos antes del 2027-12-31 (hoy 47,8%, guía 48,5% ± 100 pb): poder de precio o mix rotos (competencia china en wire bonding, cargos de inventario). (límite 2027-12-31); Ingresos de Advanced Solutions FY2027 < $150M Y pérdida operativa del segmento en FY2027: la segunda pata (TCB/packaging avanzado) no escala. (límite 2027-12-15)
- Checkpoint 12m: revenue $1,600M al 2027-10-02
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 3/4
  · inflexión de valor: Que Advanced Solutions pase a ser rentable a escala: más del doble de sistemas TCB en FY27 ($150-200M) y el primer sistema híbrido en evaluación, mientras el wire bonding sostiene el 2S FY27. (~12m)
  · funded: Autofinanciada: caja + ST $517,0M, sin deuda; FCF positivo incluso en el valle FY23-25. | estrés: Sin gap: en el bear el FCF acumulado FY27-29 es ~+$350M; no hay revolver comprometido (solo $10M de garantías) pero no hace falta.
  · qué exige el precio (cualitativo): El precio exige ~mid-cycle (EBITDA ~$150-160M a 12x en FY29 con la caja del boom); el hurdle del 15% exige ~$292M, algo que 0/3 ciclos previos lograron (todos cayeron 36-57% en ventas tras el pico).
  · test de atraso: Si Advanced Solutions escala 2 años tarde, la caja aguanta (FCF positivo en el valle; ~12 años de dividendos cubiertos), pero el valle del wire bonding llega antes que la segunda pata → FY29 se parece al bear (~$29); el costo es de oportunidad y de la pérdida del segmento (~$38M/año), no de solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable; respaldo de las probabilidades: bull 15% = juicio fundamentado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado

### MTZ  [PASS]  (convicción analista 0.35)
- Negocio/posición: Contratista E&C de infraestructura en EE.UU. (Power Delivery/T&D + large load, Clean Energy, Pipeline, Communications): vende ejecución y mano de obra calificada escasa; el poder de precio lo tiene el dueño del proyecto, MTZ captura un margen de servicio (Adj EBITDA 8-9%), no una renta. Ventaja = escala, oficios, precalificaciones y balance para avalar; comparable directo Quanta (PWR, mejor mix y gran premio), con PRIM/MYRG/DY en el mismo cuello. El crecimiento 2026 es mayormente inorgánico con deuda (~$3,3B de M&A: McKee, Superior, Murphy) y su ROIC incremental no está demostrado. Backlog 18m $24,5B (+46% a/a) [10-Q/8-K 3T26].
- Valuación que exige el precio: A $191,40 (−56,6% desde $441,43) el EV pro forma es ~$20,7B (incluye Murphy $1,25B, earn-outs $259M y minoritario $147M): ~13,9x Adj EBITDA TTM, ~11,2x el perímetro completo 2026 (~$1,85B), 21x EPS ajustado 2026E y 15,4x el consenso 2027 ($12,41). Con 10x al año 3 y el desapalancamiento del base, el precio equivale a un EBITDA 2029 casi plano (~$1,8B); para rendir 15%/año hace falta ~$2,58B, que es el bull.
- Bull: La trayectoria de management (Investor Day 2028 + adquisiciones) se cumple: large load/AI y T&D aceleran, Pipeline récord y Communications reestructurada llevan el margen a 9,8%. EBITDA 2029 $2,6B a 12x → ~$362/acción.
- Bear: La tesis falla: se frena el capex de data centers, gira el ciclo de gasoductos, renovables pierden subsidios y el margen vuelve al de 2022-23 (6,3-6,8%) sobre el perímetro ampliado. EBITDA 2029 $1,19B a 9x con deuda neta ~$3,9B → ~$85/acción (−55%); el covenant de 3,5x queda con ~0,6x de margen.
- Falsador del analista: Operating income GAAP FY2027 (XBRL OperatingIncomeLoss, 10-K) < $950M (base ~$1.135M, bull ~$1.290M, bear ~$885M; FY2026E ~$870M): el camino base/bull queda descartado. (límite 2028-03-15)
- Red flags: apalancamiento_por_ma[alta], earn_outs_sin_tope[media], capex_en_leasing[media], brecha_informativa[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle (Adj EBITDA mid-cycle ~$1.700M) [8.0–11.0] · mid-cycle ebitda $1,700M · pérdida permanente si: El margen vuelve al de 2022-23 (~6,8%) sobre un perímetro comprado con deuda: EBITDA ~$1,19B × 9x contra deuda neta ~$3,9B deja ~$85/acción y el covenant de 3,5x sin margen.
- Falsadores secundarios: Backlog de 18 meses < $22.000M en DOS trimestres consecutivos Y margen Adj EBITDA trimestral < 8,0% (hoy $24,5B y 9,4%). (límite 2027-12-31); Leverage neto reportado > 3,0x al cierre de 2027 o pedido de enmienda del covenant. (límite 2028-03-15)
- Checkpoint 12m: revenue $21,000M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: 10-K FY2026 + guía 2027: Pipeline a run-rate, Communications +~200 pb, Superior/Murphy entregando su EBITDA y leverage bajando hacia ~2,5x sin más deuda. (~2m)
  · funded: Autofinanciado en operación (guía OCF >$1B 2026); revolver con $1.126M disponibles; Murphy refinanciada con notas 2030/2034. | estrés: Sin gap de solvencia en el bear (FCF positivo por working capital), pero leverage ~2,9x contra covenant 3,5x; con EBITDA ~$1,0B el covenant se rompe en el valle.
  · qué exige el precio (cualitativo): A 10x al año 3 el precio exige EBITDA 2029 ~$1,8B (plano); el hurdle 15% exige ~$2,58B (+40% sobre el perímetro completo 2026), que es el bull; tasa base margin_expand_5y ~20%.
  · test de atraso: Dos años tarde: EBITDA 2029 ~$1,9B, leverage ~2,5x en 2028 y refinanciamiento a 6-6,5% → ~$195-205/acción en 2029, retorno ~1-2%/año: no rompe el balance, destruye el retorno.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado

### EME  [PASS]  (convicción analista 0.42)
- Negocio/posición: Mayor contratista de especialidades eléctricas y mecánicas de EE.UU. (+ building services recurrente), 100% EE.UU. tras vender el RU; gana por mano de obra calificada sindicalizada, prefabricación y capacidad de fianzas ($4,36B de exposición, 23% del RPO), con capex ~0,6% de ventas y ROIC ~40%. Los data centers (N&C) pasaron de 10,7% de ventas en FY2023 a 36,7% en el 3T26 y 47% del RPO ($8,74B según el call); el margen EBITDA ajustado está en el récord de la serie (~11% vs 6,3% pre-boom 2018-22, 7,5% promedio 2018-25), uplift casi todo de margen bruto (14,8%→20,0%), ~0,7pp atribuible a mix estructural y el resto a precio por escasez de oficios. Crece menos y con menos margen que FIX (ventas +54%, margen op 16,6% en el 3T26); la oferta ya responde (9 adquisiciones en 2026, GMP/cost-plus en geografías nuevas bajan el margen mecánico a 12,1%). Compounding vía M&A+recompras, no reinversión interna; capital desplegado en el pico (impairment de $34M en el 3T26).
- Valuación que exige el precio: Precio $689,41 (−27,6% desde $951,96 de mayo; mín $579,48 el 5-nov): EV ajustado $29,6B = 13,6x EBITDA TTM récord ($2.174M), ~12,9x 2026E, ~16,6x el EBITDA mid-cycle ($1.785M); P/E 19,7x guía 2026 y 16,8x consenso 2027 ($41,06). A 11x de salida el precio solo empata (0%/año) si el EBITDA 2029 es ≥ ~$2.210M, es decir si el margen récord ~11% se sostiene; rendir el hurdle core de 12% exige EBITDA 2029 ~$3.320M a 11x (≈ el bull). El −37% mayo→noviembre es compresión de múltiplo (P/E 31,7x→19x), re-precio del grupo (FIX −44%) y la caída de −16% post-elecciones de nov-2026 (moratorias; vínculo causal = hipótesis).
- Bull: La ola de data centers sigue hasta 2029 (capex hyperscaler $1,2T en 2027 y $1,4T en 2028) y el margen EBITDA se sostiene en el récord de 11% mientras EME consolida ~$800M/año de M&A: ventas $30B y EBITDA $3.300M en 2029 a 13x → ~$1.076/acción (+16%/año).
- Bear: La tesis falla: digestión del capex de IA + moratorias estatales/locales recortan N&C a menos de la mitad y el resto cae ~10% con el ciclo no residencial; ventas 2029 $15,4B (−26%, cerca del −28,5% real de la GFC) y margen EBITDA 6,0% (entre el valle GFC ~5,5% y el pre-boom 6,3%) → EBITDA $924M a 10x normalizado → ~$288/acción (−58%).
- Falsador del analista: Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $1.900M (base ~$2.270M; FY2026E ~$2.050M; TTM subyacente ~$1.926M; bear ~$1.610M). (límite 2028-03-15)
- Red flags: concentracion_data_centers[alta], margen_en_pico[media], m_and_a_en_pico[media], brecha_informativa[baja], datos_pack[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [9.0–12.0] · mid-cycle ebitda $1,785M · pérdida permanente si: Se paga 13,6x un EBITDA récord: si el capex de data centers se digiere y el margen vuelve al 6-8,5% histórico, el EBITDA cae a ~$0,9-1,8B y el des-rating es permanente (bear −58%), aun sin riesgo de solvencia.
- Falsadores secundarios: Margen operativo no-GAAP trimestral < 8,5% Y RPO total cayendo dos trimestres seguidos durante 2027 (compuesto). (límite 2027-12-31); Una moratoria ESTATAL de construcción de data centers aprobada en Texas, Georgia u Ohio antes del 2027-12-31. (límite 2027-12-31)
- Checkpoint 12m: revenue $23,300M al 2027-12-31
- INVERTIBILIDAD [core] · riesgo escala · tracción 4/4
  · inflexión de valor: Guía 2027 y RPO de N&C con el 4T26: confirma (o no) que el margen ~10-11% y el ritmo de adjudicaciones de data centers se sostienen en 2027. (~2m)
  · funded: Autofinanciada: FCF TTM ~$1,48B, caja $774,8M, revolver $1,23B disponible (vence dic-2028); sin deuda. | estrés: Sin gap: en el bear (ventas −26%, margen 6%) el FCF acumulado sigue positivo (~$3,07B), como el OCF positivo de 2009-2011.
  · qué exige el precio (cualitativo): A 11x de salida el precio empata solo si el EBITDA 2029 ≥ ~$2.210M (margen récord sostenido); el hurdle core 12% exige ~$3.320M a 11x o ~$2.810M a 13x.
  · test de atraso: Si la ola se corre 2 años, ventas planas ~$21B y margen ~9,5% (EBITDA ~$2,0B) en 2027-28: sigue generando ~$1,3-1,5B/año de FCF sin capital externo; el costo es de valuación (~$550-600/acción por des-rating a 10-11x), no de solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 23% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 27% = juicio fundamentado; mid-cycle ebitda $1,785M SUPERA el récord histórico $928M de la serie — no es normalización sino expansión (revisar)

### AAOI  [PASS]  (convicción analista 0.30)
- Negocio/posición: Fabricante verticalmente integrado (láseres propios en Texas) de transceptores 400G/800G/1.6T para IA (58% del revenue 3T26) y equipos CATV (41%) [10-Q 3T26]. Captura menos renta que el hyperscaler (precios máximos en los LTA), los dueños de DSP/InP y los líderes chinos: margen bruto non-GAAP 28,7% y bajando vs margen neto ~31% de Innolight [Yahoo, vigencia no comprobada]; sus ventajas son fabricar en EE.UU. y contratos plurianuales con mínimos. Concentración extrema (top-10 = 99%; top-3 41/28/23%) y la tesis depende más del ciclo de capex de IA que de un moat; reinvierte ~$2.500M en capacidad a un retorno incremental de ~12% antes de impuestos, financiado con emisiones.
- Valuación que exige el precio: Precio $31,65 (−86,5% desde $233,67); EV corregido ~$2.515M (el del pack usa una liquidez de 2015): 3,4x ventas TTM, ~1,0x ventas 2027 de consenso, ~9x EPS 2027 de consenso ($3,50), EBITDA TTM ≈ −$8M. Para 15%/año a 3 años hace falta ~$48/acción a fin de 2029 ≈ EBITDA FY2029 ~$740M a 7x con certeza; con 30% de riesgo de un bear tipo 2018 el base tendría que dar ~$957M.
- Bull: Los LTA y el pronóstico de >$10.000M del cliente se materializan: ventas 2029 $3.600M, margen bruto 32%, EBITDA $1.012M a 9x → $83,61/acción pese a $500M de emisión.
- Bear: El ciclo de ópticas gira en 2028 (sobre-oferta + CPO + recorte de capex de IA) y AOI repite 2017-19 con ~$2.500M de capex hundido: ventas 2029 $1.000M, EBITDA $25M, EV = 0,5x ventas (peor valuación real) → $2,85/acción (−91%).
- Falsador del analista: Revenue FY2027 (XBRL del 10-K FY2027) menor a $1.850M: base $2.100M, bull $2.450M, bear ~$1.800M; mínimo contractual del LTA #2 ~$1.500M de 800G en 2027. (límite 2028-03-15)
- Red flags: dilucion[alta], funding_por_emisiones[alta], concentracion_clientes[alta], ciclo_boom_bust[media], covenants[media], dependencia_china[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [7.0–9.0] · mid-cycle ebitda $300M · pérdida permanente si: El ciclo de ópticas gira con ~$2.500M de capacidad ya hundida y pagada con emisiones: el EBITDA vuelve a ~0 como en 2018-2024 y el valor cae al piso de valle (0,5x ventas) menos el convertible → ~$3/acción (−91%).
- Falsadores secundarios: Operating income GAAP FY2028 menor a $0 (base +$354M, bull +$562M, bear −$106M). (límite 2029-03-15); Margen bruto non-GAAP < 26% en DOS trimestres consecutivos antes del 2027-12-31 (hoy 28,7%, guía 4T 29,5-31%). (límite 2027-12-31); Emisión de equity NUEVA más allá del ATM de $550M (otro ATM, convertible o colocación) antes del 2027-12-31. (límite 2027-12-31)
- Checkpoint 12m: revenue $2,100M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Entregas del LTA #2 (800G hecho en EE.UU. desde el 1T27) y revenue 2027 ≥$2.000M con MB ≥29,5% (~12m)
  · funded: La capacidad de 500k unidades/mes está mayormente pagada (anticipos $465,7M); caja ~$631M + EWB $200M ≈ $830M contra ~$1.030M de compromisos firmes: el salto a 1M unidades NO está financiado sin el ATM. | estrés: En el bear hacen falta ~$300M de equity a ~$15 (20M acciones) y los covenants del EWB (FCCR ≥1,25x) se rompen en 2028.
  · qué exige el precio (cualitativo): 15%/año exige ~$48/acción a fin de 2029 ≈ EBITDA FY2029 ~$740M a 7x con certeza (mi base $692M); sostener ventas >40% CAGR 3 años, que logra una minoría chica de empresas.
  · test de atraso: Si todo sale bien pero 2 años tarde, los $928,8M de compromisos igual se pagan: FCF 2027-28 ~−$800M, ~$500-700M de equity a ~$30 (+20% acciones) y valor base ~$28-35 ≈ el precio actual; se pierde el retorno por dilución, no por quiebra.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c5: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle ebitda $300M SUPERA el récord histórico $19M de la serie — no es normalización sino expansión (revisar)

### GLXY  [PASS]  (convicción analista 0.30)
- Negocio/posición: Tres negocios pegados en una Up-C (385,74M unidades): (a) Helios, desarrollador de data centers en West Texas con 526 MW de carga IT alquilados 100% a CoreWeave a 15 años (133 MW entregados; adjusted EBITDA del segmento $69M en el 3T26, margen ~87%) [10-Q 3T26]; (b) una financiera cripto (trading, préstamos, asset management) cíclica, con adjusted EBITDA de $2M (FY23), $113M (FY24), $247M récord (FY25) y −$39M (9m26) [EX-99.3]; (c) una cartera propia de ~$1.700M neta que domina el resultado GAAP. La ventaja de Helios es energía aprobada en ERCOT (1,63 GW con Base Load confirmado el 17-dic-2026), no tecnología: Galaxy captura una renta de infraestructura solo mientras pague un único inquilino no-IG; no se puede determinar su posición relativa en precio por MW frente a IREN/CIFR/WULF/HUT/CORZ/APLD. Todo el flujo, y más, se reinvierte en Phase II/III con deuda de proyecto al 9,875%.
- Valuación que exige el precio: Precio $9,57 (−73,5% desde $36,10); EV ajustado ~$5.018M (pack $4.298M + $720M de ajustes); múltiplos TTM negativos (adjusted EBITDA TTM −$327M, net income TTM −$460M); P/B 1,24x (1,46x sobre el book ajustado). El precio, sin retorno, exige ~8,8x el EBITDA base de 2029 ($1.130M) ejecutado con probabilidad 1; con mi bull/base implica P(bear≈0) ≈ 40%, y para rendir 15% P(bear) tendría que ser ≤ ~9%. Mi base ($12,89) está por debajo de todos los targets de analistas (Goldman $16 al 14-dic, según TIKR) porque carga la deuda al 9,875%, el capex pendiente y no valora Helios II sin contrato.
- Bull: Helios II se alquila en 2027 a un hyperscaler IG, CoreWeave se normaliza y la financiera vuelve al récord: EBITDA de salida 2029 de $1.845M a 12,5x (cap 8%) ⇒ $27,73 por acción, con el exchangeable 2029 convertido.
- Bear: La tesis falla: CoreWeave entra en distress y renegocia la renta, Phase III queda a medio alquilar, Helios II sin inquilino y la cripto sigue en invierno; con la garantía de finalización ilimitada el capex no se puede cortar y el equity queda en ~0.
- Falsador del analista: Unidades en circulación (Class A + Class B de la portada del 10-Q/10-K) > 430.000.000 antes del 2027-12-31 (hoy 385,7M): el financiamiento del plan salió por dilución forzada. (límite 2027-12-31)
- Red flags: concentracion_cliente[alta], apalancamiento[alta], litigio[media], brecha_informativa[media]
- Underwriting: arquetipo infra · métrica obligatoria cobertura_ig (PV del NOI contratado con contraparte IG / (EV ajustado + capex pendiente)); la cobertura contratada no-IG es 0,72 (0,43 ajustada por crédito) [0.0–0.0] · pérdida permanente si: Distress de CoreWeave (único inquilino, no-IG) que fuerza una concesión de renta mientras Galaxy carga ~$6.000M de deuda de proyecto al 9-12% y una garantía de finalización ilimitada: el equity queda en ~0.
- Falsadores secundarios: CoreWeave anuncia una enmienda del lease de Helios que baja la renta, o entra en Chapter 11 / default de pago, antes del 2027-12-31. (límite 2027-12-31); Phase II no inició renta de ninguna data hall al 2027-09-30 Y la deuda de Phase III no cerró al 2027-09-30. (límite 2027-09-30)
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 3/4
  · inflexión de valor: Inicio de renta de Phase II (entregas desde el 2T27) y cierre de la deuda de Phase III en el 1S27. (~6m)
  · funded: Phase II completa ($3.500M de notas + equity); Phase III con el equity aportado y deuda de proyecto NO comprometida; sin revolver corporativo. | estrés: ~$1.500-2.000M si Phase III no consigue deuda y la cripto sigue en invierno; se cubriría con el ATM ($500M, dilutivo), venta de venture y caja: capacidad teórica, no garantizada.
  · qué exige el precio (cualitativo): Sin retorno, el precio exige ~8,8x el EBITDA base 2029 ($1.130M) con probabilidad 1; para 15%/año hace falta EBITDA 2029 de $1.195M a 10x y P(bear) ≤ ~9%. El bull exige un megaproyecto en fecha y presupuesto (tasa base ~8%).
  · test de atraso: Si Phase II/III arrancan la renta dos años tarde, ~$4.800M de deuda de proyecto al 9-10% sin renta ⇒ ~$0,9-1,0B de quema extra, con el term loan de DB venciendo en ago-2028; −$2,3 a −$2,6 por acción y el CAGR del base cae de ~10% a ~2-3% (dilución y refinanciación cara, no necesariamente quiebra).
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado

### 034020.KS  [REVIEW]  (convicción analista 0.35)
- Negocio/posición: Fabricante de equipos nucleares (100% del mercado coreano), turbinas a gas grandes (uno de solo 5 fabricantes en el mundo [DART 3T26]; 25 GT contratadas a sep-26) y de vapor (21,1% de cuota fuera de Corea/China [McCoy vía DART]) y contratista EPC; consolida a Bobcat (48,23%) y Fuel Cell (30,33%), que se valúan a mercado aparte. Tiene posición de capacidad en cuellos reales (GT, forja nuclear) pero aún no la convierte en margen: EBIT del segmento 3,0-4,7% 2023-9M26 [DART], frente a márgenes de dos dígitos de GE Vernova. La tesis depende de que la mezcla nuclear/GT suba el margen (guía 9,9% en 2030) y de que el sector siga invirtiendo; la oferta de GT responde en 2026-2028 (todos los OEM expanden capacidad).
- Valuación que exige el precio: EV del segmento ₩37,58T (USD 28.085M) = market cap ₩35,73T − participaciones ₩2,89T + deuda neta matriz ₩4,75T: ~62× EBITDA TTM (~₩608B), 85× EBIT TTM, ~27× el EBITDA 2030 que la propia empresa promete; P/E consolidado TTM ~164×, NTM ~125×; −59,8% desde el máximo de 52s. Para rendir 0%/año a 5 años el segmento necesita EBITDA 2031 ≈ ₩1,49T a 25×; para 15%/año ≈ ₩2,86T a 25× (2,1-2,6× la guía 2030).
- Bull: Superciclo pleno: AP1000 en EE.UU. con Doosan en componentes, SMR en serie desde 2029 y GT ≥10/año + LTSA llevan las ventas del segmento a ₩15T y el margen EBITDA a 13,5% en 2031, con anticipos que vuelven positivo el capital de trabajo. A 25× vale USD 60,05/acción (+7,5%/año): ni el bull alcanza el hurdle.
- Bear: La tesis falla: el ciclo de GT para IA se da vuelta después de 2027, los megaproyectos nucleares se atrasan (Dukovany ya perdió la obra; Shymkent en renegociación) y el margen queda en el piso real (EBIT 3,3%, EBITDA 5,5%). Con deuda neta ~8-11× EBITDA la empresa amplía capital ₩1,0T como en 2020/2022; a 20× (= 1,1× ventas, el valle real de oct-2023) vale USD 7,96 (−81%).
- Falsador del analista: EBIT del segmento Doosan Enerbility FY2027 < ₩450.000M (≈USD 336M; margen <~5%): la inflexión de margen no está ocurriendo (límite 2028-03-31)
- Red flags: funding_por_deuda[alta], valuacion_extrema[alta], ganancia_atribuible_minima[media], ejecucion_epc[media], overhang_controlante[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle del segmento Enerbility [12.0–20.0] · mid-cycle ebitda $374M · pérdida permanente si: Se paga ~62× EBITDA por un negocio de margen 3-5%: si el margen no se acerca a ~10% y los megapedidos nucleares se atrasan, el múltiplo converge a pares OEM y la deuda (~7,5× EBITDA) fuerza ampliación de capital o venta de Bobcat → pérdida permanente.
- Falsadores secundarios: FCF de la matriz FY2027 negativo Y deuda neta de la matriz > ₩5,0T al cierre 2027 (el funding por deuda no se revierte) (límite 2028-03-31); Pedidos del segmento FY2027 < ₩10T (vs guía ₩13,3T 2026 y ₩16,4T 2030) (límite 2028-02-28)
- Checkpoint 12m: revenue $6,650M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 3/4
  · inflexión de valor: Resultados FY2026 (feb-mar 2027): EBIT del segmento vs guía ₩395,9B y recuperación del FCF en el 4T; luego pedidos nucleares grandes desde 2S27. (~12m)
  · funded: No autofinanciada: FCF matriz −₩1,35T en 9M26; vencimientos <12m ₩3,94T vs caja ₩0,22T + líneas no usadas ₩1,01T → depende del rollover bancario; respaldo: Bobcat ₩2,2T (15% prendado). | estrés: Con 2 años más de FCF −₩0,4T/año la deuda neta llega a ~₩5,5T (~8× EBITDA); covenants por calificación BBB- pueden acelerar préstamos justo en el valle.
  · qué exige el precio (cualitativo): EBITDA del segmento 2031 ≈ ₩1,49T a 25× para 0%/año y ≈ ₩2,86T a 25× para 15%/año (2,1-2,6× la guía 2030); exige además expansión de margen sostenida (~20% de tasa base).
  · test de atraso: Si todo sale bien pero 2 años tarde: margen 2031 ~1,5-2 pp debajo del base, FCF negativo hasta 2029, deuda ~₩5,5T, EBITDA 2031 ~₩1,0T → ~₩25.000/acción (−55%); sobrevive con rollover y venta parcial de Bobcat.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c1: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c2: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c3: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c4: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c5: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c6: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado; ajuste de balance 'Participación cotizada en Doosan Bobcat (46.176.250 acciones, 48,23%) ' (activo no operativo) NO aplicado: fuente media_o_busqueda; ajuste de balance 'Participación cotizada en Doosan Fuel Cell (22.780.229 comunes × ₩28.3' (activo no operativo) NO aplicado: fuente media_o_busqueda; ajuste de balance 'Pasivos por arrendamiento de la matriz (corriente ₩37.335M + no corrie' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda

### STRL  [PASS]  (convicción analista 0.40)
- Negocio/posición: Contratista de site development y eléctrico (CEC) para data centers, fabs y manufactura: E-Infrastructure es 79% del revenue 9M26 con margen operativo 22,6% en el 3T26 (10-Q), más rutas (13%) y losas residenciales (8%). Captura valor por capacidad de ejecución a escala y relación repetida por fases con pocos clientes grandes (top-4 = 27% del segmento en 2025, 10-K), no por un cuello propio; la oferta responde vía M&A y entrada de contratistas regionales. El castigo es sectorial (IESC −57%, MTZ −59%, DY −69% desde máximos; Yahoo 2026-12-23, vigencia: hoy) y STRL es la más castigada (−71%) cotizando ~10x EV/EBITDA TTM vs FIX 17x/EME 13,5x, que tienen más servicio recurrente. Reinversión limitada (capex ~3% del revenue): el capital se recicla en recompras (a ~$679 en el 3T, pro-cíclico) y compras de site development a ~6-7x EBITDA (Stone Ridge, Birdsong).
- Valuación que exige el precio: EV económico $9.132M (caja disponible $16,8M + earn-outs $49M; el pack cuenta $200M de caja de JV): 10,7x EBITDA TTM $850M, 10,0x FY26 guía $910M, P/E 10,7x el EPS ajustado 2027 de consenso, −70,6% desde el máximo de $1.005,68. Con la estructura del base, el precio rinde 0% si el EBITDA 2029 es ~$858M a 9x y exige ~$1.373M a 9x para 15%/año: descuenta reversión del ciclo, no crecimiento.
- Bull: El capex de IA/semis sigue creciendo hasta 2029; CEC escala y las fases posteriores de los campus sostienen margen 20%: EBITDA 2029 $1.600M a 11x → $629/acción.
- Bear: La tesis FALLA: el ciclo de construcción de data centers se corta en 2027-28 (financiamiento de desarrolladores + restricciones estatales), rutas sin fondos federales plenos; EBITDA 2029 $400M (≈ negocio 2023-24 + adquisiciones a volumen deprimido) a 8x → $116,77 (−60%).
- Falsador del analista: Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $800M: FY2026 ~$850M, base FY2027 ~$980M, bull ~$1.150M, bear ~$740M; el consenso (EPS ajustado $27,56) implica ~$1,05B+. (límite 2028-03-15)
- Red flags: caja_no_disponible[alta], conversion_de_caja[media], concentracion_ciclo[alta], riesgo_politico[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [8.0–10.0] · mid-cycle ebitda $750M · pérdida permanente si: El ciclo de construcción de data centers se corta en 2027-28 (financiamiento + política estatal): EBITDA vuelve a ~$400M (negocio 2023-24 + adquisiciones deprimidas), 8x → ~$117/acción (−60%).
- Falsadores secundarios: Backlog firmado < $3.500M en dos trimestres consecutivos de 2027 Y book-to-burn de backlog combinado < 1,0x en esos trimestres. (límite 2027-12-31); Texas u otro estado donde opera E-Infrastructure aprueba una moratoria/pausa a la construcción de data centers nuevos que alcanza proyectos de Sterling. (límite 2027-12-31)
- Checkpoint 12m: revenue $5,550M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Guía FY2027 y vuelta del backlog firmado a crecer (book-to-burn >1x) tras el 0,9x del 3T26. (~5m)
  · funded: Autofinanciado: FCF TTM $471M + revolver $1,4B disponible (covenants 3,5x/3,0x, en cumplimiento). | estrés: Sin gap: en el bear el FCF sigue positivo; desarme de anticipos ~−$210M; deuda neta pico ~$300-450M ≤1,1x EBITDA.
  · qué exige el precio (cualitativo): Para 15%/año exige EBITDA 2029 ~$1.373M a 9x (+51% vs 2026, seguir al consenso sin ciclo bajista); la tasa base de sostener ≥20% de crecimiento 3 años es ~22%.
  · test de atraso: Si el ciclo se pausa 2027-28 y vuelve 2029-30: sigue rentable con FCF positivo, deuda neta ≤1x EBITDA, sin emisión; el valor a 3 años se parece al bear (~$120-180) y el retorno se difiere.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c5: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle ebitda $750M SUPERA el récord histórico $483M de la serie — no es normalización sino expansión (revisar)

### MOD  [PASS]  (convicción analista 0.30)
- Negocio/posición: Tras escindir Performance Technologies (1-oct-2026), Modexus (ex Modine) es un pure-play de enfriamiento: Data Centers (~$1.108M FY26; chillers con free cooling, AHU, CRAH, CDU) y Commercial HVAC (~$974M); FY26 continuo ~$2.100M de ventas y $301M de EBITDA ajustado (14,7%) [Investor Day, 18-nov-2026]. Captura valor por capacidad y velocidad de entrega para pocos hyperscalers (un cliente ~11% de ventas FY26; acuerdo de >$4.000M en 2027-29 con depósito de $165M [10-K FY26]), no por un cuello propietario: el margen bruto de Data Centers cayó 470 pb a 19,7% en el 2T FY27 por supply chain mientras la oferta (Vertiv, Trane, Carrier, la propia Modexus) expande capacidad; posición relativa no determinable con datos públicos. Desde el 8-dic-2026 la acción está bajo una oferta en efectivo de Samsung a $267,35: el negocio importa solo para el valor de ruptura.
- Valuación que exige el precio: Precio $252,40 (−21,9% desde $323,25; mínimo $87,84 el 5-nov): EV pro forma $13.799M = 28,5x el EBITDA ajustado FY27E ($485M) y ~16,3x el FY28 de consenso implícito (~$845M); P/E forward ~31x. El precio solo exige que el deal cierre: spread $14,95 (5,9%), ~10,8% anualizado si cierra en julio-2027, ~4% si se estira a jun-2028. Samsung paga ~30,7x el FY27E, 17,8x el FY28 y 13,2x el FY29 de consenso: prepaga tres años de ejecución. Movimientos >30%: caída jun→nov por márgenes de Data Centers (1T y 2T), ex-distribución de THRM (~$14) y un −32% oct→nov sin causa identificada; luego +152% sobre el no afectado ($106,10) por el deal.
- Bull: Aparece una oferta superadora o Samsung mejora el precio ~10%: $295/acción (+16,9%) a 1 año. Probabilidad baja: la prima ya es 87-152% y el múltiplo 31x el EBITDA FY27E.
- Bear: El deal se rompe (CFIUS/antitrust/inversión extranjera o voto < 2/3) y la acción vuelve al standalone: EBITDA FY28 $600M (−29% vs consenso implícito) a 11x, FCF −$150M → $113,12 (−55%).
- Falsador del analista: El Merger Agreement con Samsung se termina (8-K ítem 1.02), o el voto no llega a 2/3 de las acciones en circulación, o CFIUS/una autoridad antitrust o de inversión extranjera lo bloquea, o al 2027-12-08 (End Date) no cerró sin extensión regulatoria. (límite 2027-12-08)
- Red flags: deal_binario[alta], fcf_negativo[media], margen_data_centers[media], concentracion_clientes[media], brecha_informativa[baja], datos_pack[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [12.0–15.0] · mid-cycle ebitda $485M · pérdida permanente si: Ruptura del deal con Samsung (CFIUS/antitrust/voto de 2/3): la acción vuelve al standalone (~$113, −55%) porque hoy cotiza ~2x su valor a mitad de ciclo ($101-129).
- Falsadores secundarios: Revenue FY2027 (10-K, XBRL, solo operaciones continuas) menor a $2.900M (guía $3.100-3.200M; 1S continuo ~$1.300M; base $3.100M, bear $3.000M). (límite 2027-06-15); Spread contra $267,35 mayor a 15% (precio < $227) durante 10 ruedas antes del cierre. (límite 2027-12-08)
- Checkpoint 12m: revenue $4,200M al 2028-03-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Autorizaciones de HSR/CFIUS/inversión extranjera y voto de 2/3 que llevan al cierre en efectivo a $267,35 (mediados de 2027). (~7m)
  · funded: No aplica al accionista: Samsung paga con caja propia, sin condición de financiamiento. Standalone: caja $150,6M + revolver disponible ~$283M tras el cobro de $198,6M. | estrés: Si el deal se rompe y el FCF sigue en −$150M a −$250M/año, la línea + el covenant (≤3,5x) cubren ~2 años sin emisión; capacidad teórica, el covenant se aprieta en el estrés.
  · qué exige el precio (cualitativo): Solo el cierre del deal (spread 5,9%). Standalone, $252 exige ~28,5x el EBITDA FY27E o ~16x el FY28 de consenso: el deal prepaga tres años de ejecución.
  · test de atraso: Si el cierre se estira a jun-2028, el mismo +5,9% en ~1,46 años rinde ~4%/año (debajo de la tasa libre de riesgo) y sube la chance de ruptura; standalone, el atraso del ramp cuesta valuación (10-12x), no solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c7: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable; respaldo de las probabilidades: bull 4% = juicio fundamentado · base 86% = juicio fundamentado · bear 10% = juicio fundamentado; mid-cycle ebitda $485M SUPERA el récord histórico $422M de la serie — no es normalización sino expansión (revisar)

### CIEN  [PASS]  (convicción analista 0.40)
- Negocio/posición: Proveedor puro de sistemas ópticos de mayor escala (módem coherente WaveLogic, line systems RLS, Waveserver, pluggables); cloud providers = 49% del revenue FY2026 (+74%) [EX-99.2]. Captura valor por liderazgo coherente (1,6T, 'ventaja de 2 años' según la empresa) y escala de I+D ($944M), en un mercado concentrado (Huawei, Ciena, Nokia y ZTE >80% [Dell'Oro vía Lightwave, may-2026; cuota individual no publicada]); gana posición: +36% vs mercado ~+16% en 2026 (proyección Dell'Oro). Riesgos de captura: un cliente es ~26% del revenue y los 5 mayores 57% [10-K FY2026], sustitución por IPoDWDM (Marvell, Cisco/Acacia) y $6.600M de compromisos de compra firmes contra pedidos en general cancelables; ROIC operativo FY2026 ~27%, muy por encima de su historia.
- Valuación que exige el precio: A $293,56 (−53,9% desde $637,51) el EV económico es ~$42.290M: 30,0x el EBITDA ajustado TTM ($1.407,9M, récord), ~16,9x el de la guía FY2027 (~$2.497M), P/E ajustado TTM 42,1x y ~22,7x FY2027. Para rendir el hurdle core de 12% a 3 años hace falta un EBITDA ajustado FY2029 de ~$4.180M a 14x (≈ el bull, 3,0x el récord); con base y bear fijos el precio implica P(bull) ≈ 25%. E[V] $286,0 → CAGR del valor esperado −0,9%/año (promedio ponderado de CAGR −4,9%/año), bajo el hurdle.
- Bull: El AI-WAN/scale-across es una ola plurianual: revenue FY2029 $14.000M (+29%/año desde FY2026) con margen EBITDA ajustado sostenido en 30% → EBITDA $4.200M a 18x → ~$528,5/acción (+21,7%/año), sin dilución por convertibles (strike $746,66).
- Bear: La financiación del capex de IA se corta y los hyperscalers digieren: FY2027 se salva con el backlog, pero el revenue FY2029 cae a $6.000M (−30% desde el pico) con margen al piso real (13%, FY2024-25) → EBITDA $780M a 12x normalizado → ~$73,7/acción (−74,9%), sin riesgo de solvencia.
- Falsador del analista: Revenue FY2028 (XBRL Revenues del 10-K FY2028) menor a $8.600M, es decir sin crecimiento sobre la guía FY2027 (base $9.900M, bull $11.400M, bear $7.400M; FY2026 real $6.466,5M). (límite 2028-12-31)
- Red flags: concentracion_clientes[alta], asimetria_compromisos[alta], margen_sin_historia[media], sustitucion_tecnologica[media], brecha_informativa[media], calidad_datos_pack[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [12.0–14.0] · mid-cycle ebitda $1,408M · pérdida permanente si: Si la financiación del capex de IA se corta, el EBITDA vuelve al piso real de margen (~13%) sobre ~$6.000M de revenue y el mercado lo paga a múltiplo normal (12x): −75% sin riesgo de solvencia.
- Falsadores secundarios: Margen operativo ajustado FY2027 < 24% Y margen bruto ajustado FY2027 < 44% (guía 27% ± 1% y 46% ± 1%): la expansión de margen no fue estructural aunque el revenue cumpla. (límite 2027-12-31); Backlog total al cierre del 2T27 menor a $10.900M (el del cierre de FY2026) Y revenue trimestral sin crecer secuencialmente. (límite 2027-06-30); Provisión anual por obsolescencia de inventario FY2027 > $300M o cargo por pérdidas en compromisos de compra. (límite 2027-12-31)
- Checkpoint 12m: revenue $8,600M al 2027-10-30
- INVERTIBILIDAD [core] · riesgo escala · tracción 4/4
  · inflexión de valor: Guía FY2028 (~dic-2027) y evolución del backlog trimestral desde el 1T27 (~mar-2027); la inflexión es la durabilidad de la ola AI-WAN más allá de FY2027. (~12m)
  · funded: Autofinanciado por flujo: FCF FY2026 $684,1M; liquidez $2.635,6M + revolver ~$259,5M disponible; sin necesidad de capital. | estrés: Sin gap: FCF positivo también en el bear (FCF acumulado ~$3.040M); cobertura de intereses >30x; covenant de apalancamiento secured ≈ 0x; riesgo de refinanciación de las convertibles 2031 recién post-horizonte en el bear.
  · qué exige el precio (cualitativo): Para 12%/año a 3 años: EBITDA ajustado FY2029 ~$4.180M a 14x (3,0x el récord, ~revenue $14.000M con 30% de margen); la tasa base de sostener ≥20% de CAGR de ventas 3 años es ~22%.
  · test de atraso: Si todo sale bien pero 2 años más tarde, el EBITDA FY2029 queda en ~$2.494M (guía FY2027) × 14x + caja neta ~$3.000M → ~$250/acción → CAGR −5,2%/año; sin riesgo de solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 22% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 53% = juicio fundamentado · bear 25% = juicio fundamentado

### FN  [PASS]  (convicción analista 0.35)
- Negocio/posición: Manufactura por contrato de óptica de precisión en Tailandia para OEMs y hyperscalers (data center 52,7% de las ventas del 1T FY27, +77,6% a/a; telecom/DCI 30,1%; auto/industrial 17,2%) [10-Q, nov-2026]. Captura una renta chica pero estable (margen bruto 11-13% y operativo 7-10% en 8 años; op 10,0% TTM vs Celestica 8,3%, Jabil 5,2% [StockAnalysis, 2026-12-23]) por escala en empaquetado óptico, protección de IP y no competir con sus clientes; sin poder de precio. Concentración extrema: Cisco 19,9%, NVIDIA 16,3%, Nokia 10,7%, Amazon 10,5% en FY26, con NVIDIA cayendo desde 35,1% (FY24) → los programas son portables (InnoLight/Eoptolink/manufactura interna). La oferta responde con su propia capacidad: $5,8B → ~$10B (ene-2027) → $13B con Building 11 (mediados de 2028) [transcript 1T FY27].
- Valuación que exige el precio: EV $11.853M = 20,1x EBITDA TTM ($589,9M) y ~15x EBITDA NTM (~$789M); P/E GAAP ~26,5x TTM; consenso FY27 EPS non-GAAP $19,72 (17,8x) pero excluye Pillar Two y SBC (~21,5x con impuestos reales); −53,1% desde el máximo de $748,89. Para rendir 15%/a a 3 años exige EBITDA CY2029 ~$1.375M a 13x (ventas ~$10-12B, CAGR 24-31% por 3,5 años); a 13x el precio de hoy ya equivale a un EBITDA CY2029 ~$874M (≈ el base).
- Bull: Los programas nuevos (transceptores hyperscale-directos, merchant, coherentes, NPO/CPO desde 2S FY27, 1.6T) llenan Building 10 y 11; ventas en el extremo alto del consenso FY28 ($8,7B) y $11,5B en FY30, con margen EBITDA récord 12% por mezcla y apalancamiento. EBITDA CY2029 $1.308M a 15x → ~$576/acción.
- Bear: La tesis falla: digestión del capex de óptica para IA en 2028 + portabilidad de un programa de un cliente ≥10% (el patrón NVIDIA 35%→16%), con Building 10/11 subutilizados. Ventas $5,0B y margen EBITDA 9,0% (piso FY2018/FY2020) → EBITDA $450M a 10x → ~$162/acción (−54%), sin riesgo de solvencia.
- Falsador del analista: Si las ventas de FY2028 (10-K, año al ~30-jun-2028) son menores a $6.900M, el camino base/bull queda descartado (base $7.600M, bull $8.700M, bear $5.600M). (límite 2028-08-31)
- Red flags: concentracion_clientes[alta], fcf_negativo_por_capacidad[media], calidad_non_gaap_impuestos[media], brecha_informativa[media], datos_pack[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [10.0–13.0] · mid-cycle ebitda $609M · pérdida permanente si: Digestión del capex de óptica para IA + portabilidad de un programa de cliente ≥10% con Building 10/11 subutilizados: ventas $5,0B y margen EBITDA 9% (piso FY2018/FY2020) → $450M × 10x → ~$162 (−54%), sin riesgo de solvencia.
- Falsadores secundarios: Las ventas de algún trimestre entre mar-2027 y dic-2027 son menores a $1.550M (bajo la guía del 2T de $1.600–1.650M) Y el margen operativo GAAP de ese trimestre es < 9,5%. (límite 2028-02-15); En el 10-K FY2027 un cliente ≥10% de FY26 (Cisco/NVIDIA/Nokia/Amazon) cae por debajo del 10% Y las ventas de data center del 4T FY27 crecen <10% a/a. (límite 2027-08-31)
- Checkpoint 12m: revenue $7,200M al 2027-12-24
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Llenar Building 10 (~$10B de capacidad desde ene-2027) con las rampas de transceptores hyperscale-directos/merchant/coherentes y NPO en el 2S FY27; se verifica en el 10-K FY27. (~8m)
  · funded: Autofinanciado con liquidez propia $755,8M + FCF; term loan $74,7M al 2,45%; la línea de Bank of Ayudhya es discrecional (no comprometida) y no se cuenta. | estrés: Sin gap: en el bear el capital de trabajo se libera (FCF acumulado +$755M) y la caja neta sube; en el test de atraso se consumen ~$300M de liquidez.
  · qué exige el precio (cualitativo): Para 15%/a exige EBITDA CY2029 ~$1.375M a 13x (ventas ~$10-12B, CAGR 24-31% por 3,5 años vs tasa base ~22% de sostener ≥20% 3 años); el precio de hoy a 13x ≈ EBITDA CY2029 ~$874M (el base).
  · test de atraso: Si la rampa llega dos años tarde, el capex comprometido (~$450M FY27 + ~$450M FY28) con EBITDA plano ~$750M da FCF de −$100 a −$150M/año: consume ~$300M de los $755,8M de liquidez, sin emisión; el costo es retorno (D&A de capacidad ociosa) y menos recompras.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 25% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 45% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle ebitda $609M SUPERA el récord histórico $531M de la serie — no es normalización sino expansión (revisar)

### MKSI  [REVIEW]  (convicción analista 0.42)
- Negocio/posición: Proveedor de componentes/subsistemas con IP (GM 47%) para semi/electronics/specialty; apalancado y desapalancando; comparable AEIS
- Valuación que exige el precio: EV ~$17.5B ~11.4x EBITDA FY26; para 15%/a exige EBITDA terminal ~$2.1B a 11x con desapalancamiento
- Bull: Upcycle fuerte + margen 31% + desapalancamiento
- Bear: Giro WFE + compresión de margen a 24% + apalancamiento
- Falsador del analista: Adj EBITDA margin < 25% en dos trimestres consecutivos (30.7% hoy) (límite 2027-11-30)
- Red flags: ninguna
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [8.0–12.0] · mid-cycle ebitda $1,750M · pérdida permanente si: Giro WFE + compresión de margen a 24% + apalancamiento → EBITDA $1.2B, múltiplo 9x (peor valuación real)
- Falsadores secundarios: revenue FY2027 < $5.8B Y semi no crece (límite 2028-02-28); deuda neta > $2.8B a fin 2027 pese a Ophir (límite 2028-02-28)
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 2/4
  · inflexión de valor: Upcycle WFE + desapalancamiento (Ophir + FCF) (~12m)
  · funded: FCF +$500M/a + caja $676M + Ophir $650M → desapalanca | estrés: Riesgo covenant del term loan en el valle + muro del convertible 2030
  · qué exige el precio (cualitativo): EBITDA terminal ~$2.0-2.1B a 11x para 15%/a
  · test de atraso: Aguanta (FCF+); riesgo = covenant del term loan en el valle + refi convertible 2030
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c1: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable

### LEU  [PASS]  (convicción analista 0.30)
- Negocio/posición: Hoy Centrus es un broker de SWU/LEU (revende enriquecimiento de TENEX y Orano; FY2025 GP del segmento $111,5M, 10-K) que se corta: TENEX, más de la mitad de las entregas hasta 2027, vence a fin de 2027 [10-Q 3T26]. Le suma Westerman (cilindros UF6, comprada en oct-2026 por $116M) y la opción grande: reconstruir el enriquecimiento de EE.UU. en Piketon con la AC-100M (TRL-9), única licencia HALEU y tecnología 'unobligated' para seguridad nacional. La ventaja es regulatoria/estratégica, NO de costo (sin costo/SWU publicado; el mismo ACP pasó de $1,7B a $3,5B para 3,8M SWU y USEC quebró en 2014); Urenco (margen EBITDA ~38% FY2025, cálculo propio) y Orano (GB-II +2,5M SWU por USD 1,9B, WNN) capturan el mismo déficit occidental. Reinversión enorme (hasta 96 cascadas ≈ 3,5M SWU) a un retorno incremental no demostrado.
- Valuación que exige el precio: A $77,36 (−77,6% desde $345,6) con 22,62M acciones económicas (el pack omite 2,0M pre-funded), market cap ~$1.750M y EV corregido ~$888M sobre una caja neta económica de $862,6M (~$38/acción). EV/ventas TTM ~1,95x; EV/EBITDA TTM no significativo (~$4M) y P/E GAAP ~23x inflado por intereses y la revaluación de warrants. Para solo empatar a 5 años el precio exige ~40 cascadas instaladas a fin de 2031 con margen de base (EBITDA NTM ~$165M a 17x), ≈ el plan acelerado de la empresa; implica ~34% de probabilidad de bull vs una tasa base de megaproyectos en tiempo y presupuesto de ~8%.
- Bull: El plan acelerado se cumple: 50 cascadas (1,82M SWU) a fin de 2031, SWU a $240 con prima HALEU, capex $1.400/SWU; EBITDA NTM $288M × 17x → ~$152/acción (+14,5%/año, apenas el hurdle).
- Bear: La tesis falla: sobrecosto ($2.500/SWU efectivo), atrasos de 2+ años y SWU a $160; gasta ~$1,45B y frena con 6 cascadas. Queda Westerman ($20M EBITDA × 7x) + la caja remanente → ~$9,9/acción (−87%).
- Falsador del analista: Gross profit GAAP FY2030 (XBRL GrossProfit del 10-K FY2030) menor a $60M (base ~$95M, bull ~$160M, bear ~$20M): la planta nueva no produce margen y el broker ya se apagó. (límite 2031-03-15)
- Red flags: dependencia_politica_publica[alta], dilucion[alta], concentracion_proveedor[alta], brecha_informativa[media], calidad_resultados[media], gobierno[baja]
- Underwriting: arquetipo infra · métrica obligatoria Cobertura del EV por contratos (backlog ajustado por margen / EV) [0.24–3.0] · pérdida permanente si: El buildout consume la caja ($770M-$2.000M) a un costo por SWU que no rinde el costo de capital (o se atrasa hasta chocar con los vencimientos de $402,5M en 2030 y $805M en 2032), y el equity termina valiendo Westerman + caja remanente (~$10/acción, −87%).
- Falsadores secundarios: El baseline de costo Clase 3 (esperado 1T27) o la guía de capital 2027 implican capex > $2.200/SWU-año para la primera fase, O la guía de capital 2027 supera $900M sin adelantar capacidad. (límite 2027-06-30); Sin extensión de largo plazo del lease de Piketon firmada con el DOE al 2027-06-30 (vence 2027-10-01). (límite 2027-06-30); Sin enriquecimiento de la primera cascada nueva en Piketon al 2029-12-31. (límite 2029-12-31)
- Checkpoint 12m: revenue $560M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo ingenieria · tracción 2/4
  · inflexión de valor: Baseline de costo Clase 3 (1T27) + extensión del lease de Piketon + cascada 1 fabricada (4T27); la inflexión de valor real (primera cascada enriqueciendo) es 2029, fuera de 24 meses. (~15m)
  · funded: Caja pro-forma ~$2.141M + DOE $900M por hitos cubren holgado la primera cascada (2029); no hay revolver y los warrants ($227-363) están fuera del dinero. | estrés: Con 2 años de atraso la caja llega a ~$440M a fin de 2030 sin producción (tras repagar $402,5M), y el muro de $805M de ago-2032 obliga a emitir a precios deprimidos.
  · qué exige el precio (cualitativo): Para empatar a 5 años: EBITDA NTM ~$165M a fin de 2031 (~40 cascadas con margen de base); el precio implica ~34% de bull vs tasa base mega_ontime_onbudget ~8%.
  · test de atraso: Todo bien pero 2 años tarde: producción 2031, caja ~$440M a fin de 2030 tras el repago de $402,5M y el muro de $805M en 2032 → emisión forzada a precios bajos; el valor converge al bear-base. No hay covenants ni vencimientos antes de 2030 (no es quiebra inmediata).
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 35% = juicio fundamentado

### S  [PASS]  (convicción analista 0.35)
- Negocio/posición: Plataforma de ciberseguridad con IA (endpoint/XDR, cloud, SIEM/datos, seguridad de IA) vendida por suscripción casi toda vía canal; ARR $1.276M (+21%) y 1.754 clientes ≥$100K [10-Q 3T FY27]. Es #2-#4 detrás de CrowdStrike (comparable directo) y Microsoft: crece menos que el líder (pronóstico 3a 18,7% vs 24,8%, StockAnalysis dic-2026, estimación) y el margen bruto bajó 120 pb (77,3% non-GAAP). El NRR dejó de publicarse en número y el SBC es 27,6% del revenue, así que la ventaja tecnológica todavía no se traduce en ganancia para el accionista; en 2026 además desplegó capital fuera del core ($100M equity + $200M notas en privadas).
- Valuación que exige el precio: EV operativo ~$11.455M (market cap $11.812M − caja neta económica $357M, contando la convertible y el pasivo ITA que el pack omite) = 9,9x revenue TTM, 8,0x FY28 consenso, ~88x EBITDA non-GAAP TTM, P/E non-GAAP 100x FY27 / 71x FY28; GAAP n/m. Con salida a 7,3x ventas y los flujos base, rendir 15%/a a 5 años exige revenue FY2032 ~$3.675M (CAGR 24,9%); rendir 8%/a exige CAGR 16,1%, sobre mi base (14,2%) y cerca del consenso (18,7% a 3a).
- Bull: Líder en seguridad de IA y consolidación sobre Singularity: crece 18% compuesto hasta FY2032 (revenue $2.763M) con margen FCF 30%, y el mercado le paga 13x ventas como a Zscaler hoy. La convertible convierte por encima del cap y las recompras compensan parte de la dilución.
- Bear: La tesis falla: la consolidación de plataformas (CrowdStrike, Microsoft, Palo Alto) le quita crecimiento y precio; el revenue converge a los billings (+11%) y decae a 5% en FY2032 ($1.806M) con margen FCF 8%. El múltiplo cae a 2,5x ventas (piso real 3,3-3,4x en abr-2026 con 22% de crecimiento; Rapid7 1,9x), la convertible no convierte y se repaga con caja.
- Falsador del analista: Si el revenue FY2028 (ejercicio que cierra 2028-01-31) es menor a $1.380M (+14%), el camino base ($1.427M) queda descartado (límite 2028-03-31)
- Red flags: dilucion_sbc[alta], desaceleracion_billings[media], gobernanza[media], asignacion_capital[media], pasivo_fiscal[baja], brecha_informativa[baja], datos_pack[alta]
- Underwriting: arquetipo compounder · métrica obligatoria g sostenible: CAGR de revenue FY27→FY32 (vs g exigido 24,9% para 15%/a con salida 7,3x) [0.084–0.18] · mid-cycle revenue $2,257M · pérdida permanente si: El crecimiento decae a un dígito por la consolidación de plataformas mientras el SBC sigue diluyendo ~5%/año y el múltiplo comprime a ~2,5x ventas, dejando el valor cerca del mínimo de abril-2026.
- Falsadores secundarios: Pérdida operativa GAAP FY2028 peor que −$170M (base −$160M, bear ~−$180M): el SBC se come el apalancamiento operativo (límite 2028-03-31); ARR crece < 15% interanual Y billings (revenue + Δdeferred revenue) crecen < 10% en dos trimestres de FY2028 (límite 2027-12-31)
- Checkpoint 12m: revenue $1,427M al 2028-01-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: FY2028 (10-K ~mar-2028) con revenue ≥ ~$1,43B, margen FCF ajustado ≥13% y acciones básicas creciendo <3%: la primera vez que crecimiento + margen compensarían la dilución. (~15m)
  · funded: Autofinanciado operativamente (FCF ajustado TTM ~$74M) más liquidez de $1.637M, aunque esa caja es prestada (convertible $1.437,5M); revolver $400M sin usar. | estrés: Sin gap: en el bear la caja más el FCF cubre recompras, ITA y el repago de la convertible en oct-2031 con ~$220M de sobra más el revolver (capacidad teórica; la definición de EBITDA del covenant no está verificada).
  · qué exige el precio (cualitativo): Para 15%/a a 5 años: CAGR de revenue 24,9% (salida 7,3x) o ~18,5% si el múltiplo se mantiene en la mediana 9,5x; solo ~12% de las empresas sostiene ≥20% durante 5 años (gr_sales_20_5y).
  · test de atraso: Si el bull llega 2 años tarde (revenue FY2030 del bull, $2.071M, a 12x en dic-2031) el valor ~$63 da ~13%/a, sin riesgo de financiación: la caja y el revolver cubren la convertible.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle revenue $2,257M SUPERA el récord histórico $1,001M de la serie — no es normalización sino expansión (revisar)

### APLD  [PASS]  (convicción analista 0.30)
- Negocio/posición: APLD desarrolla y alquila campus de datacenters de IA con potencia contratada en North Dakota y Louisiana, con leases take-or-pay de 15-18 años donde el inquilino paga el fit-out. Tiene 1.560 MW firmados ($35,7B de pagos mínimos en el 10-Q más ~$5,3B del lease de nov), ~75% con contraparte IG, pero el inquilino de PF1 es CoreWeave (~27% del NOI estabilizado). Su ventaja es la potencia interconectada y la ejecución de obra; no tiene costo de capital de REIT y todo el flujo se reinvierte en obra financiada con deuda y preferido.
- Valuación que exige el precio: Con 321,55M de acciones el market cap es $3.434M y el EV corregido ~$8.519M (deuda neta ajustada $5.085M con el preferido de MAM y los costos diferidos). EV más el capex pendiente (~$20,3B) contra ~$2,30B de NOI contratado estabilizado implica ~11,3% sobre costo total, vs cap 7% en transacciones IG. Con mis bull y base, el precio implica P(bear) ≈ 31% para un retorno de 15% anual.
- Bull: Todo se entrega a tiempo y en presupuesto, se firman +600 MW nuevos a mejor precio y el preferido se refinancia en 2030: EBITDA 2031 $3.200M a cap ~7%.
- Bear: CoreWeave entra en default o renegocia y PF1 se re-arrienda −30%, el lease nuevo se cae, sobrecosto de 10% y deuda al 11%: los reclamos superan al EV y el equity queda en cero.
- Falsador del analista: Acciones en circulación (shares_outstanding) mayores a 410.000.000 antes del 2027-12-31 (base ~385-397M con Serie G a ~$12; bear ≥415M con Serie G a ~$5,5). (límite 2027-12-31)
- Red flags: credito_inquilino_ancla[alta], estructura_capital_preferido[alta], dilucion[alta], covenant_market_cap[media], escrow_regulatorio[media], concentracion_clientes[media], parte_relacionada[media], desrating_sectorial[media]
- Underwriting: arquetipo infra · métrica obligatoria cobertura_ig (PV NOI contratado IG / (EV hoy + PV capex pendiente)) [0.64–0.72] · pérdida permanente si: Crédito del inquilino ancla (CoreWeave) más el costo y la disponibilidad de ~$5-9B de financiamiento incremental: si se combinan con atraso, el PIK de MAM y el interés se comen el residual y el muro de deuda 2030-31 llega antes de estabilizar; el equity puede quedar en cero.
- Falsadores secundarios: La Louisiana PSC aprueba el ESA de Cleco Power para DF1 antes del 2027-06-30 (Escrow Outside Date de las notas 8,5% 2031). (límite 2027-06-30); CoreWeave no entra en default/Chapter 11 ni rechaza o renegocia el lease de PF1 antes del 2028-12-31. (límite 2028-12-31); El project finance de PF3 y del resto de DF1 se cierra antes del 2027-09-30 con cupón ≤10%. (límite 2027-09-30)
- Checkpoint 12m: revenue $1,500M al 2027-05-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 3/4
  · inflexión de valor: PF2 completa y PF1-B3 (CY2027), DF1 inicial 1S CY2027 y aprobación de la LPSC del ESA de Cleco antes del 30-jun-2027 (~6m)
  · funded: Parcial: caja de TopCo 2 (~$2,9B) para PF2/PF3, notas de DF1 ($1,49B, $989M en escrow) y PEPA de Serie G ($1.035M); el resto sin cerrar. | estrés: ~$7,2B no comprometidos en el base (~$5,2B de deuda de proyecto + ~$2,0B de MAM); en el bear la deuda sale al 11% y la Serie G a ~$5,5.
  · qué exige el precio (cualitativo): El precio implica P(bear) ≈ 31% al 15% anual con bull $46,53 y base $27,01; ~11,3% de rendimiento sobre costo total del contratado.
  · test de atraso: Dos años de atraso con todo lo demás bien: el PIK de MAM (12,75% con step-ups) y el interés se comen el equity y el muro 2030-31 llega antes de estabilizar; casi tan dañino como el bear.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 30% = juicio fundamentado

### BWXT  [PASS]  (convicción analista 0.45)
- Negocio/posición: Monopolio de hecho en reactores y combustible nuclear naval de EE.UU. (NFS es el único proveedor de combustible de la Marina, 10-K FY2025) frente a un monopsonio: volumen casi asegurado pero márgenes negociados (op. Government 16,8% FY2025, 19,2% 3T26); gobierno = 68% del revenue FY2025. Commercial (~1/3: CANDU, Kinectrics, PCG; médico vendido 1-dic-2026) compite con Doosan/IHI/Framatome y su ola de new-build en EE.UU. todavía no tiene pedidos. ROIC ~12% TTM (~15% sin el médico) pero ROIC incremental 2019→TTM ~5-7% (cálculo propio de XBRL): la capacidad invertida aún no rinde; crecimiento 3T26 7% orgánico.
- Valuación que exige el precio: Pro forma (recompra, refi, médico) EV ~$13,4B: 23,5x EBITDA proxy TTM, 18,7x adj. EBITDA 2027E, P/E non-GAAP 2027E ~26,5x, −43% desde el máximo $241,82. Para rendir 12%/año a 3 años exige EBITDA 2029 ~$1.079M a 16x (~$923M a 18,7x), ~17%/año desde ~$637M ex-médico; el plan 2030 de la empresa a 16x rinde ~9%. Piso histórico de valuación ~11,7-12,2x (2019/2020/2022), promedio ~15-16x; comparables CW ~22-24x, HII ~13,5x.
- Bull: Se cumple el marco del Investor Day: pedidos comerciales firmes en 2027, naval + DUECE escalan y el margen va a ~19,4%. Adj. EBITDA 2029 $1.000M a 19x → ~$211/acción.
- Bear: La ola de new-build no se convierte en pedidos y BWXT vuelve a crecer ~3%/año como en 2020-23 (su peor tramo). Adj. EBITDA 2029 $695M al piso real de valuación 11,5x → ~$84/acción (−39%), sin riesgo de solvencia.
- Falsador del analista: Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $500M: base ~$550M, bull ~$575M, bear ~$485M; la guía y el consenso implican ≥$530M. (límite 2028-03-15)
- Red flags: balance_desactualizado[media], concentracion_cliente[media], calidad_fcf[media], brecha_informativa[baja]
- Underwriting: arquetipo compounder · métrica obligatoria ROIC sobre capital invertido (NOPAT / patrimonio + deuda neta) [0.121–0.148] · pérdida permanente si: La ola de new-build no se convierte en pedidos y BWXT vuelve a crecer ~3%/año como en 2020-23: EBITDA 2029 ~$695M al piso real de 11,5x → ~$84/acción (−39%), sin riesgo de solvencia.
- Falsadores secundarios: Al 2027-12-31 BWXT no anunció ningún pedido firme de equipos pesados para un reactor nuevo en EE.UU. Y el backlog de Commercial Operations es < $2.000M (hoy $2.074M). (límite 2027-12-31); Adj. EBITDA de Government Operations FY2027 crece menos de 5% (guía: un dígito alto a dos dígitos bajos). (límite 2028-03-15)
- Checkpoint 12m: revenue $4,050M al 2027-12-31
- INVERTIBILIDAD [core] · riesgo escala · tracción 4/4
  · inflexión de valor: Conversión del pipeline comercial en pedidos firmes en 2027 (primer new-build de EE.UU.) y monetización de la capacidad ya invertida. (~12m)
  · funded: Autofinanciada: FCF guía 2026 $350-360M y 2027 similar; revolver $1.250M con $1.248,6M disponibles al 30-sep (vence nov-2031). | estrés: Sin gap: en el bear el FCF ~$330-340M/año cubre el dividendo (~$100M) y baja deuda; covenant 4,0x vs ~1,75x pro forma.
  · qué exige el precio (cualitativo): ~17%/año de EBITDA 2026-29 a 17x de salida (~13% si sostiene 18,7x) para rendir 12%; el plan 2030 de la empresa a 16x rinde ~9%/año.
  · test de atraso: Si los pedidos comerciales llegan en 2029 y no en 2027, el EBITDA 2029 queda cerca del base ($850-890M) y el múltiplo sin catalizador: valor ~$150-156, ~3-4%/año; sin pérdida de capital (el naval sostiene el flujo), con costo de oportunidad.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 22% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 58% = juicio fundamentado · bear 20% = juicio fundamentado

### AVAV  [PASS]  (convicción analista 0.35)
- Negocio/posición: Contratista de defensa de plataformas autónomas (drones tácticos, Switchblade, contra-drones LOCUST) más un segmento espacio/ciber (SCDE) heredado de BlueHalo; el cliente manda (gobierno de EE.UU. ~85% y DoD ~63% del revenue FY26 [10-K FY26]) y captura renta de diseño/calificación, no de precio. AxS crece +31% a/a con margen de segmento 17,4% y SCDE cae −15% en el semestre [10-Q 2T FY27]; la respuesta de la oferta es fuerte (Drone Dominance premió entrantes baratos; no se puede determinar la cuota de AV). Comparable KTOS: guía 2027 Adj EBITDA $230-240M (~11% de margen, +18-22%) a ~21x vs AV ~23x con más margen y menos crecimiento; reinversión cara (capex 12-13% del revenue FY27) con ROIC actual ~4-5%.
- Valuación que exige el precio: EV ajustado ~$7,50B (market cap $7,28B + deuda neta ajustada $224,3M) = 23,5x Adj EBITDA TTM, 23,1x guía FY27, ~19x consenso FY28; P/E non-GAAP 39x FY27; −40,8% en 2026 y +43% sobre el mínimo de nov-2026. Para rendir 15%/año a 4 años exige Adj EBITDA NTM a dic-2030 de ~$820M a 16x (~$730M a 18x): el plan FY2030 del management completo valuado al múltiplo de hoy, o sea el escenario bull.
- Bull: Se cumple el plan del management (FY2030 ~$3,7B de revenue, margen Adj EBITDA 19%, LOCUST >$1B): Adj EBITDA NTM dic-2030 $798M a 18x ⇒ ~$275,6/acción.
- Bear: El presupuesto de drones se reparte entre proveedores baratos, Switchblade pierde precio/volumen y SCDE se achica: revenue plano ~$2,2-2,3B, margen 12%, conversión 40%; Adj EBITDA $276M a 12x ⇒ ~$54,5/acción (−62%), sin quiebra pero con refinanciación cara del convertible 2030.
- Falsador del analista: Revenue FY2028 (ejercicio que cierra el 30-abr-2028) menor a $2.350M: el base exige $2.530M y el bull $2.700M; el bear ($2.150M) lo dispara. Hoy no está disparado (guía FY27 $2,175-2,275B). (límite 2028-07-15)
- Red flags: conversion_caja[alta], control_interno[alta], goodwill[media], refinanciacion[media], overhang[media], litigio[media], brecha_informativa[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/Adj EBITDA mid-cycle [12.0–18.0] · mid-cycle ebitda $305M · pérdida permanente si: El presupuesto de drones se reparte entre entrantes baratos y AV queda con revenue plano, margen 12% y conversión de caja pobre, refinanciando el convertible 2030 con deuda cara: ~$54,5 (−62%).
- Falsadores secundarios: FCF FY2028 (OCF − capex) negativo Y margen Adj EBITDA FY2028 < 15%: el crecimiento no convierte ni a caja ni a margen. (límite 2028-07-15); Al 2029-12-31 el convertible de $747,5M (jul-2030) no está refinanciado ni el revolver extendido, o se anuncia emisión de acciones para pagarlo. (límite 2029-12-31); Nuevo impairment de goodwill > $200M o nuevo 8-K 4.02 antes del 2027-12-31. (límite 2027-12-31)
- Checkpoint 12m: revenue $2,359M al 2027-10-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: FY27 cerrado con revenue ≥$2,175B y 4T a ~19,5% de margen Adj EBITDA (lo que modela el CFO), y primer año de FCF positivo (FY29 en el base). (~7m)
  · funded: Financiado hasta FY29: líquidos reales $509,5M + revolver $336,8M disponibles (vence oct-2029); no requiere emisión para el hito. | estrés: En el bear los líquidos llegan a ~$355M a jul-2030 contra $747,5M del convertible: gap ~$390M + caja mínima, a cubrir con ~$700M de deuda (~2,6x EBITDA) o ~7M acciones a ~$55.
  · qué exige el precio (cualitativo): Adj EBITDA NTM a dic-2030 de ~$820M a 16x (~$730M a 18x) para 15%/año: el plan FY2030 completo (margen 18-20% sobre $3,5-4,0B) más un año, al múltiplo de hoy.
  · test de atraso: Si todo sale bien pero 2 años tarde, el EBITDA NTM a dic-2030 es ~$472M; a 16x y FCF ~0 ⇒ ~$139/acción (~0% en 4 años). Sin riesgo de solvencia (<1,6x para refinanciar), costo de oportunidad total.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle ebitda $305M SUPERA el récord histórico $108M de la serie — no es normalización sino expansión (revisar)

### TE  [PASS]  (convicción analista 0.25)
- Negocio/posición: Ensamblador de módulos solares en Texas (G1_Dallas, 5 GW) que construye una fab de celdas TOPCon (G2_Austin, 2,1 GW, $510M, sin financiar); hoy ~99% de las ventas van al Grupo Trina, que además le vende $643M de insumos en 9M26 [10-Q 3T26]. El valor de la cadena está en la celda doméstica y en la elegibilidad al 45X (≈7 c/W por módulo), no en el ensamblado: sin 45X ni reintegros arancelarios el margen bruto 9M26 es ≈ −13,6% y el EBITDA proxy ≈ −$267M/año (cálculo propio sobre 10-Q/EX-99.1). Comparable FSLR: EV/EBITDA TTM 6,07x con margen bruto 49% y núcleo rentable [stockanalysis, 22-dic-2026]; T1 no tiene EBITDA positivo en su historia (récord −$62M FY2023). La tesis depende casi entera de política pública (45X/232/FEOC) y de financiar G2 antes del escalón del 45X (2030-2032); no hay reinversión rentable demostrada.
- Valuación que exige el precio: Precio $0,5684, −95,5% desde $12,49 (4-jun-2026); market cap pro forma ~$235M con 413,4M acciones y EV económico ~$940M (deuda a principal $739M + preferidas $69,6M + pasivos de Europa $54M − caja pro forma $158M). EV/ventas TTM ~0,96x; EV/EBITDA TTM no significativo (EBITDA proxy TTM −$82,5M), P/E no aplica; EV/EBITDA FY2027 base ~9,2x. Para rendir 20%/año a 3 años hace falta un E[V] de $0,98 a fin de 2029; el precio implica p(éxito) ≈ 24-46% vs ~12% razonado.
- Bull: El paquete de deuda de G2 cierra en 1S27 con poco equity, el 45X se monetiza y la guía integrada ($375-450M de EBITDA) se cumple en 2029; los warrants se ejercen y las preferidas convierten.
- Bear: La tesis falla: el 45X se pierde o queda trabado (SEC/FEOC) y/o G2 no se financia; con el núcleo perdiendo ~$267M/año sin subsidio, las preferidas redimibles en dic-2027 y amortizaciones, la empresa se reestructura y el común queda en cero.
- Falsador del analista: Utilidad bruta GAAP FY2027 (gross_profit, que incluye el 45X) menor a $130M (base ~$217M, bull ~$297M, bear negativo). (límite 2028-03-31)
- Red flags: regulatorio[alta], dilucion[alta], balance[alta], concentracion_parte_relacionada[alta], controles[media], brecha_informativa[media], datos_pack[media]
- Underwriting: arquetipo pre_revenue · métrica obligatoria funding_gap [250000000.0–450000000.0] · pérdida permanente si: El 45X se pierde o se traba (SEC/FEOC) o G2 no se financia: con el núcleo perdiendo ~$267M/año sin subsidio, $739M de deuda y $69,6M de preferidas redimibles en dic-2027, la reestructuración deja al común en cero.
- Falsadores secundarios: Al 2027-06-30 no hay financiamiento COMPROMETIDO para el remanente de G2 (~$260M) O la SEC/IRS cuestiona formalmente la elegibilidad al 45X (Wells notice, ajuste o restatement). (límite 2027-06-30); Liquidez (caja libre + inversiones) menor a $40M en un 10-Q/10-K. (límite 2027-12-31)
- Checkpoint 12m: revenue $1,420M al 2027-12-31
- INVERTIBILIDAD [especulativa] · riesgo ingenieria · tracción 3/4
  · inflexión de valor: Cierre de un financiamiento comprometido para el remanente de G2 (~$260M) y primera celda en abril-2027, con los 45X de 2026 vendidos a precio de mercado. (~6m)
  · funded: NO financiado: caja pro forma ~$158M vs brecha ~$290-340M a dic-2027 (capex G2 ~$260M, amortizaciones $64,9M, preferidas $69,6M); ATM bloqueado por lock-up hasta ~mar-2027 y el paquete de deuda sigue sin documentos. | estrés: Si el 45X se traba, el EBITDA pasa a ≈ −$267M/año y no hay capacidad teórica de cobertura: reestructuración.
  · qué exige el precio (cualitativo): A $0,5684 el precio implica p(éxito) ≈ 24% (≈ 46% con hurdle 20%) contra ~12% razonado (tasa base mega_ontime_onbudget ~8%, G2 ya atrasado y sobre presupuesto).
  · test de atraso: Si G2 produce 2 años tarde, pierde los años de 45X pleno de celdas, entra directo al escalón de 2030 y cubre la brecha de 2027 con equity de distress: el atraso ≈ el bear, no es neutral.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 12% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 45% = juicio fundamentado · bear 43% = juicio fundamentado

### ZETA  [REVIEW]  (convicción analista 0.40)
- Negocio/posición: Plataforma de marketing basada en datos (ZMP + Data Cloud de identidad propia + AthenaOS) que cobra suscripción, uso y servicios; híbrido software+media con margen bruto ex-D&A ~60% y 29% del revenue "integrated platform" (3T26, 10-Q). El valor se captura en el presupuesto de marketing del cliente vía dato propio + IA; compite contra dueños de canal y clouds integrados (Salesforce compra Braze por ~$5,66B de EV, oct-2026, 8-K de Braze) — no hay cuello, la ventaja es dato + switching cost, durabilidad media por regulación de privacidad. Crece ~27-30% orgánico (FY24-3T26, definición de la empresa) más M&A serial (LiveIntent, Marigold, Tealium); NRR 128% FY25 y 212 Super-Scaled con ARPU $2,0M (+22%) [10-K FY25 / EX-99.1 3T26; vigencia del NRR no comprobada]. La reinversión (M&A pagado con acciones + SBC ~11% de ventas) tiene recorrido pero ROIC incremental no medible (primer año GAAP positivo; déficit acumulado $1.026,6M).
- Valuación que exige el precio: EV pro-forma ~$10,26B (265,7M acciones × $38,05 + deuda neta ~$145M): 4,3x ventas FY27, 18,2x EBITDA ajustado FY27, 27x FCF FY27, P/E GAAP FY27 86x, ~69x (FCF−SBC); −3,3% del máximo y +165% del mínimo de 52s. Para 15%/año a 5 años exige ~$76,5/acción en 2031 → revenue FY31 ~$5,4B (CAGR ~23,5%) a 3,8x ventas, algo que logra ~12% de las empresas (≥20% 5 años). En el piso de mar-2026 el mercado pagaba ~2,0x ventas forward / ~9x EBITDA ajustado forward: el rally es mayormente re-rating.
- Bull: AthenaOS + Tealium aceleran la venta cruzada enterprise; orgánico ~19-20% sostenido, margen EBITDA ajustado 30%, SBC 6,5%: revenue FY31 $5.040M a 5,0x → ~$91,9/acción.
- Bear: La tesis falla: dueños de canal con IA y clouds integrados comoditizan la orquestación, la regulación erosiona el dato de identidad, el cliente >10% se achica; revenue se estanca en ~$2.450M con margen ajustado 19% (peor año real FY24) y 2,0x ventas → ~$18,5/acción (−51%).
- Falsador del analista: Si el revenue FY2027 es menor a $2.300M, el camino base (≥$2.390M, = guía y consenso) queda descartado (límite 2028-03-15)
- Red flags: dilucion_sbc[alta], brecha_informativa[media], concentracion_clientes[media], crecimiento_por_adquisiciones[media], regulatorio_privacidad[media], litigio[baja], datos_pack[media], valuacion_post_rally[media]
- Underwriting: arquetipo compounder · métrica obligatoria g sostenible: CAGR de revenue FY26→FY31 (vs g exigido ~23,5% para 15%/a con salida 3,8x ventas) [0.1–0.2] · mid-cycle revenue $3,751M · pérdida permanente si: El crecimiento orgánico colapsa a un dígito bajo mientras el SBC y el M&A pagado en acciones siguen diluyendo, y el múltiplo vuelve al valle de ~2x ventas de marzo-2026.
- Falsadores secundarios: Margen EBITDA ajustado FY2027 < 22% O SBC FY2027 > 11% de las ventas: el crecimiento se compra con margen o con acciones (límite 2028-03-15); Acciones en circulación (Clase A + Clase B, portada del 10-Q/10-K) > 285.000.000 al 31-dic-2027: la recompra no contiene la dilución (límite 2028-03-15)
- Checkpoint 12m: revenue $2,420M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Cumplir la guía FY27 con orgánico ex-Tealium ≥20% en el 1S27 mientras el SBC baja de ~10% de ventas y la cuenta de acciones neta deja de crecer. (~8m)
  · funded: Autofinanciado: FCF 9M26 ~$181M, caja $340M al 30-sep (antes de pagar $175M por Tealium) + revolver $750M sin usar (vence 2031); covenants 3,25x/1,25x holgados (~0,4x de apalancamiento neto). | estrés: Sin gap: en el bear el FCF sigue ~$290M/año; el riesgo es dilución por SBC/M&A, no solvencia.
  · qué exige el precio (cualitativo): 15%/año a 5 años exige revenue FY31 ~$5,4B (CAGR ~23,5%) a 3,8x, o sostener 4,3x+ ventas con crecimiento que decelera; ≥20% de CAGR 5 años lo logra ~12% de las empresas.
  · test de atraso: Si todo sale bien pero 2 años tarde (revenue FY31 ~$3.255M), a 3,8x el valor es ~$45-46 → ~3,5%/año; sin riesgo de solvencia (FCF positivo, covenants holgados), el costo es de oportunidad + dilución continua.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle revenue $3,751M SUPERA el récord histórico $1,305M de la serie — no es normalización sino expansión (revisar)

### VICR  [PASS]  (convicción analista 0.35)
- Negocio/posición: Módulos de potencia propios (VPD/current multipliers para procesadores de IA, fab propia en Andover) + licencias de patentes: margen bruto de producto ~52% y regalías ~100% (menos ~20% de honorarios legales) [10-Q 3T26]. Captura valor si sus patentes VPD se sostienen frente a MPS/Infineon/Delta (ITC 337-TA-1484 y 1526); si caen, la renta se la llevan los proveedores de escala (MPWR revenue TTM $3,74B). Concentración extrema (mayoría de Advanced Products de uno o pocos clientes [10-K FY2025]) e historia de pérdida de diseño en 2023-24 (ventas −11,4%, acción −81% hasta $30,90). Reinversión: Fab-2/Fab-3 para ~5x de capacidad, autofinanciada (costo no publicado).
- Valuación que exige el precio: Precio $132,67 (−65,3% del máximo $382,65); EV $5.609M = 34,8x EBITDA TTM $161M (~22x run-rate 4T26, 17,5x mi base 2027, 14,9x el consenso 2027); P/E ~51x TTM normalizado y 21,9x el EPS 2027 de consenso. Rendir 15%/año a 3 años exige EBITDA FY2029 ~$545M a 16x; 10%/año exige ~$470M, que es mi base.
- Bull: VPD 2ª gen se vuelve estándar y la ITC fuerza licencias: ventas 2029 $1.700M (producto $1.250M + regalías $450M), EBITDA $765M a 20x → $339,64/acción.
- Bear: La IP VPD no se sostiene y Vicor pierde diseños como en 2023-24: ventas 2029 $430M, EBITDA $55M (entre el piso limpio $24-37M y el récord $69M) al múltiplo del valle real 18x → $35,90/acción (−72,9%).
- Falsador del analista: Op. income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $230M: base ~$291M, bull ~$330M, bear ~$200M; el consenso (EPS $6,07) implica ~$345M. (límite 2028-03-15)
- Red flags: calidad_de_ingresos[alta], dependencia_legal[alta], concentracion_clientes[alta], gobernanza[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [14.0–18.0] · mid-cycle ebitda $220M · pérdida permanente si: La ITC/las cortes no sostienen las patentes VPD y los hyperscalers compran VPD de 1ª gen a proveedores de escala: regalías ~$50M, producto ~$380M con Fab-2 pagada, valuado al valle de 2024 → ~$36/acción (−73%).
- Falsadores secundarios: Regalías trimestrales < $35M en DOS trimestres consecutivos de 2027 (piso del CFO $43M). (límite 2028-02-28); La ITC (337-TA-1484 ~may-2027 o 337-TA-1526 ~ene/may-2028) encuentra NO violación o invalidez de la patente de Vicor. (límite 2028-05-31); Backlog < $300M al cierre de cualquier trimestre de 2027 Y margen bruto de producto < 48%. (límite 2028-02-28)
- Checkpoint 12m: revenue $840M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 4/4
  · inflexión de valor: Regalías ≥$43M/trim sostenidas en 2027 con el hyperscaler activo, determinación inicial ITC 337-TA-1484 (~may-2027) y Fab-2 con equipos en el 2T27. (~6m)
  · funded: Caja $513M sin deuda + FCF (3T26 $53,6M): Fab-2 y Fab-3 financiadas con recursos propios según la empresa; costo no publicado. | estrés: Sin gap: en el bear la caja neta sube a ~$770M en 2029; no hay revolver pero tampoco necesidad.
  · qué exige el precio (cualitativo): 15%/año exige EBITDA FY2029 ~$545M a 16x (3,4x el TTM): sostener ~22% de crecimiento de ventas 3 años con margen 40%+ y regalías crecientes; la tasa base de sostener ≥20% 3 años es ~22%.
  · test de atraso: Si todo llega 2 años tarde, EBITDA 2029 ~$320M a 16x → ~$124/acción (≈ −2%/año); sin emisión ni estrés de liquidez (caja neta nunca < ~$450M).
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c7: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'tech_leader_captura' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base tech_leader_captura (25%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado; mid-cycle ebitda $220M SUPERA el récord histórico $103M de la serie — no es normalización sino expansión (revisar)

### SANM  [PASS]  (convicción analista 0.40)
- Negocio/posición: EMS grande (IMS $12,4B con margen bruto 9,6%; CPS $2,2B con 12,3%) que desde oct-2025 integra racks de IA tras comprar el negocio de manufactura de ZT Systems a AMD ($1,62B + earn-out de hasta $450M; ZT aportó $5B en FY26 [10-K FY26]). Captura valor por escala, footprint en EE.UU./México/India e integración vertical, y es socio preferido de NPI de AMD con un MSA de 5 años. Pero no es un cuello: AMD nombró cuatro ODMs para Helios (Sanmina, Wiwynn, Wistron, Inventec [AMD, may-2026]) y el poder de precio lo tienen el silicio y el hyperscaler. Margen operativo GAAP 4,7% vs Jabil 5,2%, Flex 5,3% y Celestica 8,3% [Yahoo, dic-2026; agregador]. Concentración: top-10 63% y dos clientes de 16,7% y 10,1% [10-K]. La lumpiness está demostrada: las ventas pro forma pasaron de $19,1B (FY25) a $15,1B (FY26) y ZT cayó ~50%; no se puede determinar la cuota de Sanmina en Helios. Reinversión: capex $404M (FY26) y $450M (FY27E) más capital de trabajo; ROIC ~22% (con SBC), apoyado en $1,54B de anticipos de clientes; recompras de $393M en FY26 a $163,75.
- Valuación que exige el precio: Precio $182,72 (−36,7% desde el máximo de $288,68). EV ajustado $10,53B (pack + earn-out de $261M + minoritario de $209M): 9,2x el EBITDA homogéneo FY26 ($1.144M), ~7,4x el FY27 implícito en la guía, P/E NTM ~11x (Jabil 13,4x, Flex 12,5x). Para rendir 15%/año a 3 años hace falta un EBITDA FY29 de ~$1.876M a 8x (+25% sobre mi base de $1.500M), es decir, que Helios escale por encima de la guía con margen récord. El precio también supera el valor mid-cycle alto ($165).
- Bull: Helios y una segunda plataforma escalan por encima del consenso (FY28 $21,67B): ventas $25B en FY29 con margen EBITDA de 8% y re-rating a 9,5x, hacia ~$343/acción (+23%/año).
- Bear: Helios queda chico o se reparte entre cuatro ODMs, hay digestión de capex de IA y el core vuelve a un valle tipo FY20/FY24: ventas $11,5B y EBITDA $575M (5,0%) en FY29, a 6,0x normalizado, ~$56/acción (−69%). Sin riesgo de solvencia.
- Falsador del analista: Ventas FY2027 (10-K, XBRL Revenues) menores a $16.500M (guía $17,5–19,5B; consenso $18,49B; base $18,0B; bear $15,0B). (límite 2027-11-30)
- Red flags: concentracion_programa_socio[alta], lumpiness_rack_scale[alta], concentracion_clientes[media], capital_de_trabajo_y_apalancamiento[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [6.0–8.0] · mid-cycle ebitda $1,100M · pérdida permanente si: Se paga por encima del valor mid-cycle por un ramp de Helios que puede repartirse entre ODMs o no llegar. Si se repite la lumpiness de ZT con una baja del EMS, el EBITDA cae a ~$575M y el des-rating es permanente (−69%), sin riesgo de solvencia.
- Falsadores secundarios: Ventas de Cloud & AI Systems FY2027 < $6.500M Y margen operativo non-GAAP FY2027 < 6,5% (compuesto). (límite 2027-11-30); Apalancamiento neto > 2,0x (por encima del rango objetivo de la empresa) en cualquier trimestre de FY2027 sin un ramp de ventas equivalente. (límite 2027-11-30)
- Checkpoint 12m: revenue $18,000M al 2027-10-02
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 3/4
  · inflexión de valor: Que Cloud & AI Systems pase de $884M/trimestre (4T26) a ≥$2,0B/trimestre en el 3T–4T FY27 con el ramp de Helios (lo exige la guía de $7,5–9,0B). (~9m)
  · funded: Autofinanciada: caja $1,68B + revolver $1,49B sin usar (vence oct-2031) + DDTL $600M (hasta abr-2027); el capital de trabajo de FY27 (~$560M) se cubre sin emitir. | estrés: Sin gap: en el bear (EBITDA $575M) la cobertura de intereses es ~5x (covenant 3,0x) y la deuda neta/EBITDA ~1x (covenant 4,0x). El covenant se rompe recién con EBITDA < ~$350M, debajo del peor año real.
  · qué exige el precio (cualitativo): 15%/año a 3 años exige un EBITDA FY29 de ~$1.876M a 8x (~$23,5B de ventas a 8%); 12% exige ~$1.740M. El bull exige ~20% de CAGR de ventas por 3 años (gr_sales_20_3y ~22%).
  · test de atraso: Si Helios se corre 2 años: ventas ~$15–16B y EBITDA ~$1,1–1,2B en FY27–28, FCF ~$400–500M/año sin capital externo. El valor en FY29 queda ~$165–180 (cerca del mid-cycle alto): se pierden ~3 años de retorno, no hay pérdida permanente grande.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 53% = juicio fundamentado · bear 27% = juicio fundamentado; mid-cycle ebitda $1,100M SUPERA el récord histórico $863M de la serie — no es normalización sino expansión (revisar)

### LYC.AX  [PASS]  (convicción analista 0.35)
- Negocio/posición: Minero-procesador integrado de tierras raras (Mt Weld → Kalgoorlie/Kuantan) que vende óxidos NdPr y pesadas separadas (Dy, Tb, Sm); reporta en A$ con año fiscal a 30-jun. Captura valor en la SEPARACIÓN fuera de China: se declara el único productor comercial de óxidos livianos y pesados fuera de China [AR FY26, declaración] y lo muestra en el ASP récord A$102,1/kg de Q1 FY27 (pisos >50% de la producción, prima pesada), pero es tomador de precio del NdPr chino con piso parcial (JARE 5.000 tpa a US$110/kg). Comparable directo MP Materials (1.018t NdPr y Adj EBITDA US$41,1M en 3T26 vs 2.082t de Lynas; múltiplo de MP no verificado). El salto de FY26 es sobre todo SECTOR (NdPr chino US$55,0 → US$100,8/kg jun-25→jun-26) con volumen +11%; la oferta responde (sobreoferta ex-China a US$95/kg, Benchmark ago-2026) y la reinversión (HRE A$294M con +63% de sobrecosto, 12 ktpa, Caldeira US$498M) depende del precio.
- Valuación que exige el precio: A A$16,32 (US$10,59; −27% del máximo de 52s) el EV es A$15,6bn: 40x EBITDA FY26, ~35x TTM estimado, ~27x mi EBITDA FY27 base y P/E ~38x el consenso FY27. Con 1.075,8M acciones post-Meteoric, para solo sostener el precio a 3 años a 18x el EBITDA FY29 tiene que ser ~A$937M (≈ NdPr chino ~US$122 con 9.000t); para el hurdle de 15%/año, ~A$1,45bn (= mi bull). El mercado nunca le pagó menos de ~9x ventas / ~22x EBITDA TTM en 2,5 años (mínimo oct-2026), pero eso fue sobre EBITDA deprimido o en rampa.
- Bull: Escalada de controles chinos y demanda ex-China de imanes llevan el NdPr a ~US$140/kg sostenido; Lynas llega a 10.500t y cobra prima pesada: EBITDA FY29 A$1.478M (margen 62%), 16x → A$22,77/acción.
- Bear: El NdPr vuelve a US$60/kg (nivel real FY24-25) por sobreoferta ex-China y/o China inundando; la rampa se estanca en 8.000t y solo el piso JARE sostiene 5.000t: EBITDA FY29 A$300M, 20x (el peor múltiplo real) → A$6,61 (−59,5%). Sin el piso, el EBITDA sería ~A$0-50M, peor que FY24-25.
- Falsador del analista: Beneficio operativo (profit from operating activities, operating_income_loss) del FY2028 (año a 30-jun-2028) < A$300M (US$194.666.000): el camino base/bull queda descartado (límite 2028-09-30)
- Red flags: precio_commodity[alta], sobrecosto_capex[media], gobierno_corporativo[media], regulatorio[media], impuestos[media], dilucion[baja], brecha_informativa[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [16.0–20.0] · mid-cycle ebitda $344M · pérdida permanente si: El NdPr vuelve a ~US$60/kg con la base de costos de hoy y la prima estratégica se desinfla: el EBITDA cae a ~A$300M (A$0-50M sin el piso JARE) y a 20x la acción vale ~A$6,6 (−60%).
- Falsadores secundarios: Precio del NdPr chino (SMM/Asian Metal) promedio < US$80/kg en dos trimestres consecutivos Y ASP trimestral de Lynas < A$75/kg (compuesto) (límite 2028-06-30); Lynas Malaysia sin plan de craqueo alternativo acordado con el regulador para mar-2028 (condición de la licencia) (límite 2028-03-31); FID de Caldeira con capex > US$600M o producción corrida >12 meses vs el DFS (límite 2027-12-31)
- Checkpoint 12m: revenue $837M al 2027-06-30
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Producción de gadolinio (inicios de FY28) e itrio (inicios de CY28) de la HRE ampliada y rampa del NdPr hacia 900 t/mes (Q1 FY27: 694 t/mes). (~9m)
  · funded: Financiado con caja: A$1.212,5M a sep-2026 y FCF positivo (FY26 ~A$147M; Q1 FY27 ~A$65M); HRE A$294M cubierta. | estrés: Sin gap: en el bear (NdPr US$60) el FCF FY27-29 sigue positivo (~A$242M) difiriendo Caldeira y 12 ktpa; JARE amortiza US$66M en FY27-29, cubierto con caja. Covenants del JARE no publicados.
  · qué exige el precio (cualitativo): Para sostener el precio a 3 años a 18x: EBITDA FY29 ~A$937M (NdPr ~US$122); para 15%/año: ~A$1,45bn (= bull), ventas +34%/año vs tasa base gr_sales_20_3y ~22%.
  · test de atraso: Si el precio alto y el volumen llegan 2 años tarde (FY31), la caja y el FCF positivo sostienen el plan sin emitir, pero el bull descontado 2 años más al 15% cae a ~A$17,2, casi igual al precio: con atraso ni el bull rinde el hurdle.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado

### POET  [REVIEW]  (convicción analista 0.25)
- Negocio/posición: Diseñador fab-light de optical engines (800G/1.6T) y fuentes de luz externas sobre su Optical Interposer (integración a nivel de oblea sin alineación activa); vende a fabricantes de módulos (Lessengers, LITEON, Lumilens), no a hyperscalers. Pre-revenue comercial: ventas FY2025 $1,07M [20-F] y TTM $2,4M [3T26] contra un mercado de óptica Ethernet para IA de $26.000M en 2026 [LightCounting vía MD&A, vigencia no comprobada] → no se puede determinar la posición relativa: margen bruto y precio por engine NO publicados (IFRS sin costo de ventas). Ventaja tecnológica (81 patentes) no probada en volumen frente a incumbentes integrados con fotónica de silicio; reinversión con retorno incremental desconocido pese a $774M de caja.
- Valuación que exige el precio: Precio $4,08 (−80% desde $20,81 del 14-may-2026); market cap $711M vs caja neta $766M al 30-sep → EV −$55M (≈ −$29M tras la quema estimada del 4T26); P/E y EV/EBITDA no aplican. Para rendir el hurdle de especulativa (20%/año a 5 años) el valor 2031 debe ser ≥$10,15/acción → EV ≈ $1.760M → ventas 2031 de ~$440M a 4x o ~$700M a 2,5x, es decir P(bull) ≥ ~66% vs 15% razonado.
- Bull: El Optical Interposer gana en volumen: Lumilens escala hacia $500M, 1.6T rampa en 2027-28 y Blazar/ELS entra en CPO; ventas 2031 $600M con GM 40% y EBITDA 23%. Salida 4,0x ventas → $13,47/acción (27%/año), con todos los warrants hasta $8,25 ejercidos.
- Bear: La tesis falla: los engines no pasan de nicho (rendimiento/calificación, clientes de segunda línea, incumbentes integrados) y la gerencia sigue gastando en capacidad comprometida y M&A/préstamos que no rinden. Ventas 2031 $40M (piso real: nunca facturó >$1,1M/año), EBITDA −$35M, 1,0x ventas + caja remanente → $2,27/acción (−44%).
- Falsador del analista: Revenue FY2027 (US GAAP, 10-K FY2027) menor a $18M (base 2027 $30M, bull $45M, bear $15M; consenso $28,6M). (límite 2028-03-31)
- Red flags: hitos_incumplidos[alta], perdida_de_cliente[alta], dilucion[alta], asignacion_de_capital[media], litigio[media], fiscal_pfic[media], brecha_informativa[media]
- Underwriting: arquetipo pre_revenue · métrica obligatoria P(bull) razonada vs P(bull) implícita en el precio al hurdle 20% a 5 años [0.12–0.18] · pérdida permanente si: La caja ($766M netos) se consume en capacidad, M&A y préstamos mientras los engines no pasan de nicho, y la dilución (SBC + 89,7M instrumentos) reparte el remanente: bear $2,27 (−44%).
- Falsadores secundarios: Margen bruto US GAAP FY2027 < 15% Y revenue FY2027 > $18M (compuesto): vende pero la economía unitaria no funciona. (límite 2028-03-31); Caja + inversiones de corto plazo al 31-dic-2027 < $600M (base ~$651M; bear ~$600M con M&A). (límite 2028-03-31); Al 30-sep-2027 no empezó la amortización de la consideración diferida de Lumilens (= sin ingresos de producto de Lumilens). (límite 2027-11-15)
- Checkpoint 12m: revenue $30M al 2027-12-31
- INVERTIBILIDAD [especulativa] · riesgo ingenieria · tracción 2/4
  · inflexión de valor: Entrega del backlog (30.000 engines) en 1S27 y primer margen bruto US GAAP publicado (10-K FY2026, 1-mar-2027); línea nueva lista a mediados de 2027. (~6m)
  · funded: Totalmente financiado: $774M de caja libre (GICs <1 año) contra una quema de ~$67M/año; sin deuda relevante. | estrés: Ninguno: aun en el bear la caja neta termina 2031 en ~$430M.
  · qué exige el precio (cualitativo): Para 20%/año a 5 años: ventas 2031 ~$440M a 4x o ~$700M a 2,5x (el bull); P(bull) implícita ~66% vs 15% razonado. Sin tasa base aplicable para crecer desde $5M.
  · test de atraso: Si todo sale bien pero 2 años más tarde (ventas 2031 ~$130M), la quema acumulada sube a ~$325M y el EV terminal baja a ~$325M → ~$3,8/acción en 2031 (−7% vs hoy): sin riesgo de solvencia, el costo es valor.
- ⓘ Observaciones del Verificador (no bloquean — contexto): c2: match NO confirma — la referencia del pack (2025-12-31) es anterior al último filing (2026-03-31); central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c4: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c7: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'tech_leader_captura' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base tech_leader_captura (25%, fila sin verificar) + traslado explicado · base 40% = juicio fundamentado · bear 45% = juicio fundamentado

### SMCI  [PASS]  (convicción analista 0.33)
- Negocio/posición: Integrador de servidores y racks de IA (GPU NVIDIA/AMD, refrigeración líquida, DCBBS): compra el grueso del costo (GPUs) y retiene un margen bruto de 9–18% según el trimestre (FY26 10,8%; 1T FY27 12,7%) y operativo histórico 3–11% (promedio 5,85%) — el valor de la ola lo captura sobre todo NVIDIA y el poder de precio está en clientes muy concentrados (un cliente = 44,0% de las ventas del 1T FY27 [10-Q]). Gana volumen más rápido que sus comparables (+298% a/a vs Dell +103%, Celestica +83% [Yahoo, 23-dic-2026]) pero con la mitad del margen bruto de Dell (11,4% vs 20,1%); la cuota exacta no es determinable. La oferta responde (Dell, HPE, ODMs taiwaneses) y la empresa declara precio agresivo para ganar cuota [10-K FY26]; la reinversión es casi toda capital de trabajo, que solo se libera cuando el crecimiento se frena.
- Valuación que exige el precio: Con la deuda correcta (bancos $3,98B + convertibles $4,73B − liquidez $7,06B = deuda neta ~$1,64B) y la preferida mandatoria a su preferencia ($4,31B), EV ≈ $23,1B: 4,9x EBITDA TTM ($4,71B), ~3,4x NTM, 0,43x ventas TTM, P/E fwd ~3,9x (consenso FY27 $6,52 [TIKR]) y −49,5% desde el máximo de $51,40. Con los flujos de base (FCF acumulado $7,9B, 6,5x, 845M acciones), rendir 0% a 3 años exige un EBITDA FY29 de ~$2,4B (−67% vs el run-rate FY27 ~$7,3B) y rendir 15%/año ~$4,2B (≈ el mid-cycle); si la caja no llega al común, 15%/año exige ~$5,4B.
- Bull: La ola de capex de IA sigue (hyperscalers 2027 +29–58%), SMCI sostiene cuota y un margen bruto ~12% con DCBBS/servicios, y el riesgo legal se cierra sin cargos corporativos: EBITDA FY29 $10,9B, FCF acumulado $10,6B, salida 8,5x → ~$118,8/acción.
- Bear: La tesis falla: digestión del capex de IA en 2028-29, pérdida/recorte del cliente del 44% y presión de ODMs llevan las ventas a ~$30B con el margen operativo en el piso real de la serie (~3,5%): EBITDA FY29 $1,15B, FCF acumulado $3,0B (prepagos que se revierten, compromisos no cancelables de $33,3B, multa supuesta), salida 6,5x → ~$10,3/acción (−60%).
- Falsador del analista: Operating income GAAP FY2028 (10-K FY28, XBRL OperatingIncomeLoss) menor a $3.500M (base $6,57B; bull $9,5B; bear $1,08B; TTM hoy $4,65B). (límite 2028-09-15)
- Red flags: legal_exportaciones[alta], controles_internos[alta], concentracion[alta], dilucion[alta], funding[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [6.0–7.5] · mid-cycle ebitda $4,100M · pérdida permanente si: Fin del boom de IA + pérdida del cliente del 44% llevan el EBITDA al piso de margen (~$1,15B sobre ~$30B de ventas) mientras la preferida convierte en el máximo (156,8M acciones): bear ~$10,3 (−60%); una acusación corporativa que corte GPUs lo empeora.
- Falsadores secundarios: Margen bruto GAAP trimestral < 9,5% en DOS trimestres consecutivos durante FY2027-28 (12,7% hoy; guía 2S FY27 ~11,4%). (límite 2028-06-30); La empresa es acusada penalmente o sancionada por BIS (orden de denegación / restricción de exportación) por el desvío de servidores a China. (límite 2027-12-31); OCF acumulado de 2T-4T FY27 negativo Y nueva emisión de acciones/ATM o convertible. (límite 2027-09-15)
- Checkpoint 12m: revenue $77,600M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Conversión del pico en caja: OCF positivo y material en 2T-4T FY27 (10-Q feb/may-2027, 10-K ago-2027) sin nuevas emisiones, con margen bruto ≥~10%. (~9m)
  · funded: Caja $6,9B (de la cual $965M en el exterior) cubre los vencimientos de $4,2B hasta mar-2029 con FCF de base; revolvers JPM ($2,0B, vence dic-2030) y CTBC ($1,76B, ene-2027 extensible) dibujados ~100%; covenant deuda neta/EBITDA ≤3,0x con holgura. | estrés: Con 2 años de atraso (ventas ~$60B, FCF ~−$0,5B/año) quedan ~$3,5–4B de caja a mar-2029 tras pagar los convertibles 2028/2029; depende de rolar el CTBC; costo probable: deuda cara o ATM.
  · qué exige el precio (cualitativo): Con los flujos de base, rendir 0% exige EBITDA FY29 ~$2,4B y 15%/año ~$4,2B (≈ el mid-cycle, sin necesidad de crecer); sin la caja, ~$5,4B. El bull (p=0,15) se ancla en gr_sales_20_3y (~22%).
  · test de atraso: Dos años de atraso (land/power/shells): ventas FY27-28 ~$60B, capital de trabajo +$4B, FCF ~−$0,5B/año, caja ~$3,5–4B a mar-2029 tras los convertibles; covenant aguanta; valor ~$40/acción (EBITDA FY29 ~$5,0B × 6,5x): la demora sola no rompe la tesis, sí junto con caída de margen.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 45% = juicio fundamentado · bear 40% = juicio fundamentado; mid-cycle ebitda $4,100M SUPERA el récord histórico $2,823M de la serie — no es normalización sino expansión (revisar)

### AMKR  [PASS]  (convicción analista 0.35)
- Negocio/posición: Segundo OSAT global y el único de escala con sede y fábrica (Arizona, en obra) en EE.UU.; cobra por ensamble/test con costo fijo alto, y el poder de precio está del lado del cliente (Apple 29,8% y Qualcomm 11,1% de las ventas 2025 [10-K]). En el 3T26 creció +0,2% interanual con margen bruto 18,3% [10-Q], mientras ASE (ATM) creció +51,0% con margen 30,6% [ASE 3T26 vía finviz, 29-oct-2026]: hoy NO gana posición relativa en la ola de IA y su mejora de margen es de mix, no de volumen. La reinversión es el centro: súper-ciclo de capex (Arizona ~$12B en dos fases [TNW, sep-2026], Corea, Vietnam) financiado con anticipos de clientes y una convertible; el retorno incremental (Arizona fase 1 margen bruto >30% a escala según la empresa) no está probado.
- Valuación que exige el precio: A $30,25 (−68,7% desde $96,68) el EV es $7.587M ($8.296M con arrendamientos y anticipos): 5,4x/5,9x EBITDA TTM, P/E TTM 12,2x, dentro de la banda histórica 4-8x (piso abr-2025 2,9x; pico jun-2026 ~18x). Con la deuda económica que deja el capex 2026-29, el precio descuenta un EBITDA 2029 de ~$2,04B a 6x (≈ el base); rendir 15%/año exige ~$2,66B a 6x o un re-rating a ~8x.
- Bull: Se cumple el camino del Investor Day: Computación/IA +30%/año, Arizona fase 1 acrecienta desde 2028 y el margen EBITDA llega a 22,5% (expansión sobre el récord de 21,6%). Ventas 2029 $10,8B, EBITDA $2,43B a 8x → ~$61,4/acción.
- Bear: La tesis falla: Comunicaciones (Apple/Android) sigue cayendo, ASE/TSMC capturan el volumen IA, llega un valle de semis en 2028-29 y Arizona opera sub-utilizada. EBITDA 2029 $1,15B (nivel real FY2023-25, margen 15,6% bajo el peor real de 16,4%) a 5x con ~$2,3B de deuda económica → ~$13,6/acción (−55%).
- Falsador del analista: Ventas FY2027 de Amkor < $7.700M (FY2026E ~$7,52B; mi base exige $8,10B, el bear $7,60B; el consenso espera $8,59B y la gerencia Computación +30%). (límite 2028-02-28)
- Red flags: fcf_negativo_capex[alta], anticipos_clientes_deuda_en_especie[alta], concentracion_clientes[alta], posicion_competitiva[media], brecha_informativa[media], control_accionario[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [4.0–8.0] · mid-cycle ebitda $1,350M · pérdida permanente si: El súper-ciclo de capex (~$6-10B en 2026-29) se financia con anticipos y deuda mientras ASE/TSMC capturan el volumen IA y Comunicaciones cae: la capacidad queda ociosa, el EBITDA vuelve al piso de ~$1,1B y la deuda económica deja el equity en ~$13,6/acción.
- Falsadores secundarios: Margen bruto GAAP < 14,5% en DOS trimestres consecutivos de 2027 (3T26 18,3%; peor reciente 1T25 11,9%): el mix no sostiene el margen con la nueva depreciación. (límite 2028-02-28); Ventas de Computación FY2027 crecen < 15% (gerencia: '30% or more') mientras ATM de ASE sigue creciendo > 20%: pérdida de posición en IA. (límite 2028-02-28); La producción de Arizona fase 1 se corre más allá de 2028 Y el capex 2027 supera $3.500M. (límite 2028-12-31)
- Checkpoint 12m: revenue $8,100M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 3/4
  · inflexión de valor: Que el capex se convierta en EBITDA: guía de capex 2027 (feb-2027), Computación +30% en 2027 y fin de obra de Arizona fase 1 (fines de 2027) con producción en el 1S28. (~12m)
  · funded: Cubierto hasta 2027: liquidez $2,38B + revolver $1,0B sin usar + ~$3,2B de anticipos contratados ('balance solid through 2027', CFO). | estrés: Con 2 años de atraso el FCF sin anticipos 4T26-2029 ≈ −$4,5B contra ~$6,6B de capacidad teórica (caja + revolver + anticipos) menos ~$0,45B de amortizaciones: no exige emitir acciones, pero sube la deuda real a ~3x EBITDA del valle; umbrales de covenants no verificados.
  · qué exige el precio (cualitativo): A 6x el precio descuenta un EBITDA 2029 de ~$2,04B (≈ base); el hurdle de 15% exige ~$2,66B a 6x, por encima del bull salvo re-rating.
  · test de atraso: Si todo sale bien pero 2 años tarde: no hay emisión forzada (caja + revolver + anticipos ≈ $6,6B de capacidad teórica), pero el capex comprometido sin EBITDA resta ~$4-6/acción al base y el dividendo/recompra se corta; covenants (no verificados) son el punto débil.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado

### TLN  [PASS]  (convicción analista 0.35)
- Negocio/posición: IPP mercante de ~15,5 GW (~13 GW en PJM): 90% de Susquehanna (nuclear, PPA con AWS de hasta 1.920 MW a precio fijo hasta 2042), ciclos combinados nuevos Freedom/Guernsey y Cornerstone (5,4 GW comprados en 12 meses con deuda), peakers y RMR. Captura la renta de escasez de capacidad firme existente: PJM quedó 6.831 MW bajo el Reliability Requirement en la BRA 2028/29 y sin collar habría liquidado a $554,72/MW-día [PJM, jul-2026], pero el precio lo topa la política (collar extendido a 2029/30; OPSI pide collar o demora para la BRA de mayo-2027). Ventaja de posición/escala y de asignación de capital (recompras), no tecnológica; 40% del margen bruto contratado hasta 2036 [comunicado 11-nov-2026, declaración de la empresa]; posición relativa vs VST/CEG/NRG no determinable con datos públicos. Sin recorrido de reinversión orgánica relevante: el capital vuelve vía recompras (~70% del Adj FCF).
- Valuación que exige el precio: Precio $422,12 (−6,2% del máximo $449,84; +51% desde el mínimo $279,77 del 15-sep). EV económico $29.213M (pack $27.598M + monetización $1.500M + caja del ASR $115M): 15,4x Adj EBITDA TTM, 13,7x 2026E y 10,9x 2027E; P/E 13,1x consenso 2027; deuda neta/EBITDA 2027E 4,1x. El precio capitaliza ~10x un EBITDA de ~$2.900M como permanente (el régimen de capacidad del collar); para 15%/año a 3 años exige EBITDA 2029 ~$3.330M a 10x u 11,3x sobre mi base de $2.950M. Movimientos >30%: −35% jun→sep (parte sectorial, resto sin explicar) y +50% desde sep (ASR, guía 2027, contratos y rally sectorial de diciembre).
- Bull: El collar cae o se sube en el rediseño de 2027, Talen firma ~1 GW de contrato de gran carga y AWS se acelera: Adj EBITDA 2029 $3.550M a 11,5x → $852,8/acción (+102%).
- Bear: La renta de escasez se recorta después de 2030 (rediseño/collar más bajo/oferta RBP), las curvas vuelven a 2024-25 y la narrativa IA se desinfla: Adj EBITDA 2029 $1.850M (piso real 2024 a la flota actual + capacidad ya liquidada) a 9x con 4,8x de deuda → $186,8/acción (−55,8%).
- Falsador del analista: El precio RTO de capacidad que fije PJM para 2030/31 (BRA programada para mayo-2027, posiblemente demorada a mayo-2028) o un diseño de mercado aprobado por FERC para 2030/31 queda por debajo de $250/MW-día. (límite 2028-07-31)
- Red flags: deuda_oculta_en_pack[alta], calidad_adj_fcf[media], regulatorio_precio_capacidad[alta], transicion_management[baja], brecha_informativa[media], datos_pack[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [9.0–10.0] · mid-cycle ebitda $2,250M · pérdida permanente si: Rediseño del mercado/collar más bajo y oferta nueva recortan la renta de escasez de capacidad después de 2030 mientras la deuda neta económica sigue en ~4x: EBITDA hacia $1.850M y equity −56%.
- Falsadores secundarios: Adj EBITDA FY2027 reportado menor a $2.500M (piso de la guía; base $2.650M, bear $2.450M). (límite 2028-03-15); Apalancamiento neto de la empresa mayor a 4,0x a fin de 2027 Y recompras financiadas con deuda o monetizaciones nuevas. (límite 2028-03-15)
- Checkpoint 12m: revenue $5,000M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Precio de capacidad PJM 2030/31 (BRA de mayo-2027 o mayo-2028), primer precio posterior al collar vigente. (~6m)
  · funded: Autofinanciado: FCF positivo, liquidez ~$1.600M al 30-oct (caja $220M + RCF $1.350M sin usar, vence dic-2029), sin vencimientos relevantes antes de 2030. | estrés: Sin gap: en el bear el FCF sigue positivo ($710M-1.290M/año) y el interés se cubre ~2,7x con EBITDA −40%; el covenant del RCF no se verificó y el RCF se renueva en 2029.
  · qué exige el precio (cualitativo): ~10x un EBITDA de ~$2.900M permanente; para 15%/año exige EBITDA 2029 ~$3.330M a 10x u 11,3x sobre $2.950M.
  · test de atraso: Si los contratos nuevos/AWS y el desapalancamiento a 3,5x llegan 2 años tarde, no hay riesgo de solvencia (FCF positivo, sin vencimientos antes de 2030): el costo es de valor (~$2/acción/año de Adj FCF por año de atraso de AWS, menos recompras, 4x de deuda por más tiempo).
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable; respaldo de las probabilidades: bull 25% = juicio fundamentado · base 55% = juicio fundamentado · bear 20% = juicio fundamentado; mid-cycle ebitda $2,250M SUPERA el récord histórico $761M de la serie — no es normalización sino expansión (revisar)

### SYM  [PASS]  (convicción analista 0.22)
- Negocio/posición: (a) MODELO ECONÓMICO: Symbotic vende e instala sistemas de automatización para centros de distribución (CDs) de case-handling: bots, estructura y software de IA propietarios. El ingreso es mayormente reconocimiento por avance de obra de sistemas, más una base recurrente chica de software, repuestos y servicios. Los clientes prepagan, y eso genera capital de trabajo negativo: contract liabilities de $1,87B al cierre FY26 [10-K FY26, XBRL, 2026-11-23]. FY26: revenue $2.805M (+24,8%), gross profit $620M (GM 22,1%), op income $100M (primer año GAAP positivo de la serie de 7 años; FY25 −$81M) y EBITDA proxy GAAP $141M [XBRL]. Flujo: OCF $680M. Ese OCF depende en buena parte de los anticipos y no muestra generación normalizada: en Q1 FY26 la caja subió $574M, de los cuales $424M fueron el neto de un follow-on de acciones [EX-99.1 8-K 2026-02-04, sec.gov]. O sea, parte de la caja de $2,0B se financió con equity nuevo y no con generación propia. No tiene deuda financiera en XBRL.
(b) DÓNDE SE CAPTURA EL VALOR: el excedente de productividad del CD queda hoy mayormente en el cliente. Walmart (≈87% del revenue FY26, analyst_prior del dossier anterior) le vendió en 2025 su unidad ASR a SYM y en el 8-K del 29-oct-2026 sumó compromisos de hasta ~$6,9B sin calendario publicado. Un GM de 22% (14% en FY24, 19% en FY25) es de integrador de sistemas, no de plataforma de software: el comprador dominante captura buena parte del valor. En la cadena no hay un cuello que controle SYM. El cuello real es la mano de obra del CD, y la puja por la productividad la ganan el cliente y el integrador que mejor ejecute.
(c) VENTAJA: los switching costs una vez instalado son altos (sistema cerrado de punta a punta) y tiene escala de backlog: RPO ≈$22,3B [XBRL FY26], ~$22,5B a Q3 2026 según la presentación a inversores [sec.gov]. Durabilidad: depende de que la base instalada genere recurrencia. Hoy esa recurrencia no se puede medir con un número auditado separado en este update. Competidores: Ocado, AutoStore, Dematic/KION, Knapp, Witron, y además el riesgo de reinternalización por Walmart. Posición relativa vs. pares: no se puede determinar con evidencia cuantitativa fresca. No tengo márgenes ni crecimiento de AutoStore/KION de 2026 verificados en este update.
(d) DIFERENCIAL: la tesis depende sobre todo de la EMPRESA (ejecución de la conversión del backlog y suba de margen) y de UN cliente (Walmart), más que del sector. ~$11,5B del RPO es de GreenBox/Exol (JV con SoftBank, SYM tiene 35%, analyst_prior): diversifica clientes, pero el riesgo queda en una contraparte financiada por SoftBank con un modelo de warehouse-as-a-service sin probar. RESPUESTA DE LA OFERTA: hay varios integradores con capacidad, y la oferta de automatización de almacenes no está restringida. El techo de crecimiento lo pone la capacidad de instalación de SYM, no la escasez del sector. QUÉ PAGA EL MERCADO: a $34,06, EV ≈$18,6B = 6,6x revenue, 30x GP, ~132x EBITDA GAAP FY26 y ~53x un EBITDA ajustado estimado de ~$350M (estimación, no de filing). Eso sobre las ganancias del MEJOR año de la historia (récord de la serie), es decir, sin normalizar. Un integrador industrial normal cotiza a 10-15x EBITDA (juicio, vigencia no comprobada). CONTRAFÁCTICO: la automatización de almacenes puede decepcionar si Walmart termina el retrofit de sus regionales y el backlog restante (Exol) no se materializa a tiempo. REINVERSIÓN: el negocio pide poco capex (capex FY24 $42M; el dato FY26 del pack está rancio) y el crecimiento lo financian los anticipos de los clientes. El retorno incremental depende de que el GM suba. Sin historia de ROIC positivo sostenido no se puede afirmar que sea un compounder probado.
DELTA de este update: el 8-K del 2026-12-08 (items 5.02 cambio de directivos/compensación, 7.01, 9.01) NO pudo leerse: se agotó el presupuesto de búsqueda. Su contenido no está verificado (red flag brecha_informativa). La acción está −54% desde el máximo de 52 semanas ($73,97) y −13% desde el precio del dossier previo ($39,3). La caída grande no está explicada con fuente.
- Valuación que exige el precio: A $34,06 con ~606M de acciones económicas: market cap $20,65B y EV ≈$18,6B (caja $2,0B, sin deuda). Equivale a 6,6x revenue FY26, 30x GP, ~132x EBITDA GAAP (op income + D&A = $141M) y ~53x un EBITDA ajustado estimado de ~$350M, todo sobre el año récord. NTM: revenue FY27 estimado ~$3,4B → ~5,5x EV/ventas NTM. P/E trailing >150x (net income chico; no verificado en este update). Puente de expectativas: con 10% de descuento, la equity tiene que valer ~$33,3B en FY2031. Si se resta una caja terminal de ~$3,8B, el EV es ~$29,5B → a 20x hace falta EBITDA de ~$1,47B en FY31. Con margen EBITDA de 15-18%, eso es revenue de $8,2-9,8B, o sea un CAGR de 24-28% por 5 años desde $2,8B. La tasa base dice que eso lo logra ~6-12% de las empresas (gr_sales_20_5y ~12%, gr_sales_30_5y ~6%). Valor esperado por escenarios: ~$27,6/acción (0,15×$67,4 + 0,50×$32,1 + 0,35×$4,1), ≈−19% contra el precio en 5 años, por debajo de cualquier hurdle. La acción está −54% desde el máximo de 52 semanas ($73,97): la narrativa de "ya corrió" está parcialmente vencida, pero el múltiplo sobre las ganancias normalizadas sigue exigente.
- Bull: Symbotic se vuelve el estándar de automatización de CDs de case-handling en EE.UU. Convierte el RPO de $22B a un ritmo creciente, Walmart ejecuta el compromiso adicional de hasta $6,9B, GreenBox/Exol abre sitios con varios tenants y los clientes nuevos (C&S, Target, Walmex, AWG) diluyen la concentración. Con la base instalada, el software y los servicios recurrentes llevan el GM de 22% a 30%+, el EBITDA ajustado llega a ~$1,7B en FY31 y los anticipos financian el crecimiento sin emitir.
- Bear: Symbotic es un integrador cautivo de Walmart. Un GM de 22% muestra que el comprador dominante captura el excedente. Cuando Walmart termine el retrofit de sus regionales, o reinternalice ahora que la tecnología ASR pasó por SYM, el revenue vuelve a ~$2,2B. El backlog de Exol se demora porque SoftBank racionaliza capital. Las contract liabilities ($1,87B) se revierten, el OCF pasa a negativo y la caja (inflada en parte por un follow-on de $424M) se consume. El múltiplo converge al de un integrador (10x).
- Falsador del analista: Si el revenue FY2027 (10-K, cierre ~sep-2027) queda por debajo de $3,2B (crecimiento <14%), la conversión del backlog contratado está fallando y la tesis de crecimiento compuesto cae. (límite 2027-12-15)
- Red flags: brecha_informativa[alta], brecha_informativa[alta], concentracion_cliente[alta], calidad_fcf[media], dilucion[media], datos_inconsistentes[baja]
- Underwriting: arquetipo compounder · métrica obligatoria CAGR de revenue sostenible 5 años [0.15–0.25] · pérdida permanente si: Walmart termina el retrofit o reinternaliza, Exol no escala y la reversión de anticipos consume la caja mientras el múltiplo baja de ~53x a 10x EBITDA de integrador: el valor cae a casi solo la caja (~$4/acción). ⚠ underwriting INCOMPLETE (no sizar grande sobre esto)
- Falsadores secundarios: Si las contract liabilities caen por debajo de $1,2B, la reversión de anticipos está en curso y el FCF deja de financiar el crecimiento. (límite 2027-12-15); Si el flujo operativo de FY2027 es negativo, el autofinanciamiento falla y aparece riesgo de dilución. (límite 2027-12-15); Si el 8-K del 2026-12-08 (item 5.02) o uno posterior confirma la salida no planificada del CEO o del CFO, se abre revisión de gobierno y ejecución. (límite 2027-02-28)
- Checkpoint 12m: revenue $3,400M al 2027-09-30
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Conversión del compromiso de Walmart en órdenes con calendario y GM trimestral >25% sostenido en FY27 (~12m)
  · funded: Cubierto: caja de $2,0B sin deuda y anticipos de clientes; no necesita capital para el hito (aunque emitió $424M en Q1 FY26) | estrés: Si se revierten $0,9-1,0B de anticipos, la caja baja a ~$1B; sigue sin gap de solvencia, pero desaparece el colchón para financiar a Exol
  · qué exige el precio (cualitativo): Exige un CAGR de revenue de 24-28% por 5 años con margen EBITDA de 15-18% (EBITDA de ~$1,47B en FY31 a 20x). Solo ~6-12% de las empresas sostiene eso (gr_sales_20_5y / gr_sales_30_5y).
  · test de atraso: Si todo sale bien pero dos años tarde (el CAGR 15% llega desde FY28), el EBITDA de FY31 queda en ~$0,7B. A 18x más caja, eso da ~$24/acción, −30% contra el precio actual: el retraso destruye el retorno porque el precio ya exige el bull.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central C6: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; no-central C9 sin procedencia; no-central C10 sin procedencia; no-central C11 sin procedencia; calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea

### ASPI  [PASS]  (convicción analista 0.25)
- Negocio/posición: Holding de cuatro negocios en etapas distintas: radiofarmacia (PET Labs 51%, ECNP, Numed; único con revenue recurrente, margen bruto 38-44% [10-Q 3T26]), helio+LNG (Renergen, Fase 1 recién a nameplate, margen bruto −96% en el 3T26), isótopos enriquecidos (cero revenue tras 3 años [10-Q 3T26]) y QLE/HALEU (sin permiso para U-235). El valor de 5 años lo definen Renergen y la radiofarmacia, no el cuello SWU del pack; la ventaja de Renergen es un recurso raro (helio >3%) en un pico de precio por shock de oferta (Qatar/Rusia, 2026, vigencia no comprobada). Renergen fue valuada en $125M al adquirirla (ene-2026) y en ~$365M por el placement de Noble sin fairness opinion [S-4/A ENDRA dic-26]; múltiplos de comparables no verificados.
- Valuación que exige el precio: Precio $2,82 (−67% desde $8,60, +182% desde $1,00); market cap $439,5M; EV corregido ~$377M con los convertibles de QLE ($86,2M) que el pack omite. P/E y EV/EBITDA TTM no significativos (EBITDA TTM ≈ −$118M); EV/ventas TTM continuo ~23x, NTM ~6,4x (consenso FY2027 $58,65M). Para rendir 0%/año a 5 años el precio exige ~$398M de revenue de régimen en 2031 (~2,1x mi base), o P(bull) implícita ~31% vs 8-15% razonada; para el hurdle de 20%, ~$873M.
- Bull: Fase 2 completa financiada en 2027 con ~$800M de deuda DFC/SBSA, cerca de nameplate a fin de 2031 con helio ~$550/Mcf; radiofarmacia ~$90M, isótopos comerciales ~$40M y primeras ventas de HALEU: revenue de régimen $554M a 4,8x.
- Bear: La Fase 2 nunca consigue deuda vinculante o los acreedores de Tetra4 aceleran; Fase 1 sigue por debajo de nameplate, isótopos sin revenue y QLE sin licencia: queda la radiofarmacia (~$30M) y el grupo nunca tuvo EBITDA positivo (FY2024 −$26M, FY2025 −$58M).
- Falsador del analista: Revenue GAAP FY2027 (XBRL del 10-K FY2027) menor a $35M (base $47M, bull $60M, bear $30M). (límite 2028-03-31)
- Red flags: dilucion[alta], deuda_en_default[alta], financiamiento_no_comprometido[alta], ejecucion[media], gobierno_corporativo[media], datos_pack[media], brecha_informativa[media]
- Underwriting: arquetipo pre_revenue · métrica obligatoria funding_gap [250000000.0–700000000.0] · pérdida permanente si: La Fase 2 no se financia y los isótopos/QLE no llegan a escala: el grupo quema ~$240M más en 5 años financiado con acciones a ~$1, y el accionista queda con una radiofarmacia chica y caja residual (~$0,15/acción).
- Falsadores secundarios: Al 2027-12-31 no hay acuerdo definitivo vinculante de deuda senior para la Fase 2 (DFC y/o SBSA). (límite 2027-12-31); Aceleración de la deuda de Tetra4 por DFC/IDC/SBSA O ejercicio del put de SBSA o del put de MGE antes del 2027-09-30 (compuesto). (límite 2027-09-30); Sin revenue reportado por venta de isótopos enriquecidos (Si-28/Yb-176/C-14) en el 10-K FY2027. (límite 2028-03-31)
- Checkpoint 12m: revenue $47M al 2027-12-31
- INVERTIBILIDAD [especulativa] · riesgo ingenieria · tracción 2/4
  · inflexión de valor: Fase 1 entregando helio y LNG a nameplate (revenue trimestral de Helio y LNG ≥ ~$6M con margen bruto positivo) y firma de deuda senior vinculante de Fase 2 (decisión a fines del 2T27). (~9m)
  · funded: No financiado: solo caja ($201,7M) contra quema ~$105M/año (~23 meses); deuda de Fase 2 y placement de Noble no comprometidos. | estrés: ~$250M de equity hasta el breakeven del grupo sin Fase 2; ~$700M con el módulo 1 de Fase 2 (~$300M deuda).
  · qué exige el precio (cualitativo): 0%/año a 5 años exige ~$398M de revenue de régimen en 2031 (~2,1x mi base) ≈ P(bull) 31%; el hurdle de 20% exige ~$873M; tasa base mega_ontime_onbudget ~8%.
  · test de atraso: Fase 2 dos años tarde (2033): ~2 años extra de quema ($50-80M/año) + capex más caro → ~$150M más de equity a ~$2,50 (+16% acciones) y el bull pierde ~25% por acción (CAGR bajo 15%); no quiebra el holdco (deuda de proyecto en Tetra4) pero ASPI está expuesta por el préstamo intragrupo y el put de SBSA.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_ontime_onbudget' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 12% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · base 48% = tasa base mega_ontime_onbudget (8%, fila sin verificar) + traslado explicado · bear 40% = juicio fundamentado

### USAR  [PASS]  (convicción analista 0.30)
- Negocio/posición: Rollup post-SPAC mine-to-magnet fuera de China; casi todo el valor está en Serra Verde (Brasil, única mina a escala fuera de Asia de Nd/Pr/Dy/Tb), con offtake 100% take-or-pay a 15 años con US SIIE (SPV del DoW) y pisos Tb $2.050/Dy $575/NdPr $110 por kg + 70% del excedente [10-Q 3T26]. La canasta de mercado del 4T26 es ~$97/kg TREO (piso ~$43) [EX-99.1 nov-26], ~la mitad de la base de la guía de $550-650M de EBITDA (~$190/kg, óxidos) [8-K abr-26]; el downstream (LCM, imanes Stillwater) no tiene economía demostrada (margen bruto 3T26 −662%). La ventaja es geológica, contractual y política: el premio ex-China de Dy/Tb (Dy CIF Europa ~16,3x China, Benchmark oct-26) depende de controles chinos y DFARS; comparable directo MP Materials (12,8x EBITDA 2030E; Lynas 10,6x; Moelis usó 7-9x para Serra Verde, DEFM14A abr-26, vigencia no comprobada).
- Valuación que exige el precio: Market cap real ~$2.403M (430,7M acciones con la emisión de dic), EV ~$1.960M; EV/ventas TTM ~121x, EBITDA TTM ≈ −$246M (no significativo); −83% desde el máximo de $32,80. Con la dilución y deuda neta de la base, para rendir 0%/año a 5 años el precio exige EBITDA 2031 ≈ $474M a 7x, y para el hurdle de 20% ≈ $1.111M a 7x — vs ~$210M de EBITDA run-rate de Serra Verde a la canasta del 4T26 y una guía de $550-650M a canasta ~$190/kg.
- Bull: El spread ex-China de pesadas se sostiene (DFARS desde ene-27, controles chinos) y Serra Verde llega a la guía (~$600M de EBITDA con óxidos propios), con imanes y LCM rentables: EBITDA 2031 $700M a 9x, sin nueva emisión.
- Bear: El premio ex-China colapsa hacia los pisos del offtake (~$45/kg): Serra Verde apenas cubre costos (peores años reales: EBITDA 2025 −$16,5M, 2024 −$169,4M), el downstream sigue quemando y la deuda DFC + regalía (~$800M, sin recurso) se queda con Serra Verde.
- Falsador del analista: Revenue GAAP FY2027 (XBRL del 10-K FY2027) menor a $250M (base ~$365M, bull ~$560M, bear ~$230M). (límite 2028-03-31)
- Red flags: dilucion[alta], financiamiento_gobierno[alta], contraparte_unica[media], regulatorio_ambiental[media], litigio[media], datos_pack[media], brecha_informativa[baja]
- Underwriting: arquetipo pre_revenue · métrica obligatoria funding_gap [250000000.0–600000000.0] · pérdida permanente si: El premio ex-China de Dy/Tb colapsa hacia los pisos del offtake: Serra Verde no cubre su deuda DFC + regalía (~$800M, sin recurso) y el downstream sigue quemando → el accionista queda con la caja residual del holdco (~$0,70/acción) tras ~$900M de quema.
- Falsadores secundarios: Caja y equivalentes < $250M al 2027-12-31 (base ~$335M): dilución forzada anticipada. (límite 2028-03-31); Canasta de mercado de Serra Verde publicada < $60/kg TREO en dos trimestres consecutivos antes del 2027-12-31 (compuesto temporal). (límite 2027-12-31); Serra Verde no alcanza 4.000 tpa TREO run-rate al 2027-09-30 (objetivo de la empresa: 2T27). (límite 2027-09-30)
- Checkpoint 12m: revenue $365M al 2027-12-31
- INVERTIBILIDAD [especulativa] · riesgo comercial · tracción 3/4
  · inflexión de valor: Serra Verde a 4.000 tpa TREO run-rate (2T27) y 6.400 tpa a fin de 2027, con la canasta trimestral publicada como termómetro; S-K 1300 de Serra Verde en 1T27. (~12m)
  · funded: Ramp de Serra Verde con financiación propia (DFC, ~$140M sin desembolsar); plan 2027 de USAR (~$650M capex) cubierto con ~$1.110M de caja pro forma sin restricción. | estrés: Base: caja ~$335M a fin de 2027 y FCF 2028 −$169M → emisión ~$250M en 2028; con 2 años de atraso ~$500-600M. CHIPS ($1,6B) no disponible en la práctica.
  · qué exige el precio (cualitativo): EBITDA 2031 ≈ $474M a 7x para 0%/año y ≈ $1.111M a 7x para el hurdle de 20%; el bull (que exige ~el doble de la canasta actual) tiene tasa base mega_proc_minerales ~15%.
  · test de atraso: Si todo sale bien pero 2 años tarde: ~2 años extra de quema del resto (~$100-150M/año) + capex comprometido → ~$400-500M de equity adicional en 2028-29 (+17-20% de acciones a ~$5); el valor/acción del bull cae ~15-20%. Sin riesgo de quiebra del holdco (deuda sin recurso en Serra Verde, amortiza poco hasta 2030), pero sí dilución forzada y riesgo de covenants DFC.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c8: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 15% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · base 55% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · bear 30% = juicio fundamentado

### UEC  [PASS]  (convicción analista 0.35)
- Negocio/posición: Emisor en etapa de exploración (sin reservas S-K 1300) que extrae uranio por ISR en Wyoming (Christensen Ranch/Irigaray, Ludeman en construcción) y Texas (Burke Hollow/Hobson), con Sweetwater, Roughrider (Athabasca) y UR&C (conversión) en desarrollo; vende 100% a spot. Su ventaja está en los recursos (230,1M lb M&I + 100,0M lb inferidas [10-K FY2026], el mayor portafolio de EE.UU.) y en la caja sin deuda, no en la producción: produjo 229.294 lb en FY2026 y 80.399 lb en el 1T FY27, ~4% de los '~12M lb/año' de capacidad licenciada que declara [8-K dic-2026]. Su comparable directo Ur-Energy produce un volumen similar (104.586 lb drummed en el 3T26, costo de caja $40,40/lb, difirió entregas a 2029 [EX-99.1 nov-2026]) con un EV ~12 veces menor; el patrón 2025-26 de los reinicios ISR de EE.UU. es rendir por debajo de lo prometido. La reinversión (~$180M/año) todavía no tiene retorno medible.
- Valuación que exige el precio: A $5,63 (−72,3% desde $20,34) el market cap es $2.790,5M y el EV económico $2.265,7M (sin la deuda rancia de $19,8M del pack, neto de $133,8M de valores negociables y con el ARO de $43,7M); sin inventario a mercado, ~$2.108,6M = $6,39 por libra de recurso. EV/ventas TTM 60,8x sobre ingresos de trading; EV/EBITDA y P/E no aplican (EBITDA y resultado negativos; pérdida neta TTM −$184,9M); P/B 2,11x. Con base y bear fijos, el precio implica P(bull) ≈ 24% para un retorno de 0% y ≈ 83% para el hurdle de satélite del 15% (~$11,32 por acción en FY2031, ≈ el bull). E[V] $4,44 → CAGR del valor esperado −4,6% anual (promedio ponderado de los CAGR −7,4% anual).
- Bull: Los cuatro hubs ISR escalan a tiempo hasta 5,0M lb en FY2031, Roughrider entra en construcción y el uranio sube a $120 (el largo plazo ya está en $98,5): ventas de $624M con margen EBITDA comparable del 53,4% → EV $6.295M (15x operación + Roughrider $1.000M + recursos a $2/lb) → $12,98 por acción (+18,2% anual).
- Bear: La tesis falla: el ramp se estanca en ~0,9M lb (como Ur-Energy) y el uranio vuelve al piso de 2025 ($65); la empresa sigue quemando $55-120M por año, emite $150M a ~$3 y queda valuada por el piso de recursos (320M lb × $2,5/lb = $800M) → $1,95 por acción (−65%).
- Falsador del analista: Revenue FY2028 (XBRL Revenues del 10-K FY2028, año al 31-jul-2028) menor a $70.000.000: nivel donde el camino base ($99M) y el bull ($163M) quedan descartados (bear $49M; consenso FY28 $165,5M). (límite 2028-10-31)
- Red flags: ramp_lento[alta], dependencia_equity[alta], sin_reservas[media], capital_no_financiado[media], caucion_remediacion[media], calidad_datos_pack[media], brecha_informativa[media], partes_relacionadas[baja]
- Underwriting: arquetipo pre_revenue · métrica obligatoria P(bull) razonada vs P(bull) implícita en el precio al hurdle 15% a 5 años [0.1–0.15] · pérdida permanente si: El ramp ISR se estanca en ~0,9M lb con el uranio a $65: la caja se consume en $55-120M de gasto anual, se emite equity a ~$3 y el valor queda en recursos a ~$2,5/lb → $1,95 por acción (−65%).
- Falsadores secundarios: Producción del trimestre que cierra el 31-jul-2027 (4T FY27) menor a 130.000 lb (el base necesita ~165.000; la guía del 2T es de 110-125 mil). (límite 2027-10-15); Plan of Operations de Sweetwater no aprobado por el BLM al 2027-12-31 (el dashboard FAST-41 anticipa may-2027). (límite 2027-12-31); Costo de caja total > $45/lb en dos trimestres consecutivos Y producción trimestral < 150.000 lb. (límite 2028-07-31)
- Checkpoint 12m: revenue $40M al 2027-07-31
- INVERTIBILIDAD [satelite] · riesgo ingenieria · tracción 2/4
  · inflexión de valor: Producción del 2T al 4T FY27 (guía de 110-125 mil lb en el 2T; el base necesita ~165 mil en el 4T), aprobación del Plan of Operations de Sweetwater (may-2027) y primera producción de Ludeman (FY2028). (~8m)
  · funded: Caja de $434,7M sin deuda contra un gasto de ~$165M/año: el hito (ramp + Ludeman) está financiado sin ATM; ~31 meses con caja sola. | estrés: Con 1,3x de estrés, ~24 meses de caja; el bear acumula FCF −$382,7M y obliga a emitir ~$150M a precios bajos. No hay covenants ni vencimientos (sin deuda); contingencia de $67,44M de caución sin fondear.
  · qué exige el precio (cualitativo): Para 15% anual a 5 años hacen falta ~$11,32 por acción en FY2031 (EV ~$5.700M: ~5M lb/año a $120 con Roughrider en construcción), o sea P(bull) ≈ 0,83 implícita contra 0,10-0,15 razonada; la tasa base de mega_proc_minerales es ~15%.
  · test de atraso: Si todo sale bien pero 2 años más tarde: ~2,5M lb a $120 en FY2031 → EBITDA comparable ~$158M × 15x + recursos de $840M → ~$6,9 por acción (+4% anual) con una emisión de ~$300M; no hay quiebra, pero queda debajo del hurdle.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 12% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado · base 60% = juicio fundamentado · bear 28% = juicio fundamentado

### OSCR  [PASS]  (convicción analista 0.35)
- Negocio/posición: Aseguradora de salud monolínea del mercado individual ACA (~2,7M de miembros a sep-26, ~$19B de ingresos 2026E) con stack tecnológico propio y SG&A en baja (14,4% en 9M26 vs 17,3%). Es el ganador relativo del repliegue de la oferta (salida de Aetna/CVS en 2026, retroceso de Cigna en 2027), pero su economía depende de subsidios federales (APTC), del ajuste de riesgo administrado por CMS y de un piso regulatorio de MLR de 80%. Controlada por Thrive Capital (dual-class).
- Valuación que exige el precio: Con 310,7M de acciones (Class A + B), market cap $7,9B y un EV de aseguradora de ~$7,97B (deuda $432M menos $360M de caja libre del holding; el float regulado NO es caja), el precio paga ~8,6x el EBITDA 2026E ($926M) y ~9,9x P/E 2026E. A ~8x estable eso exige ~$1,0B de EBITDA sostenido (~5% de margen sobre ~$20B): que 2026 sea el nivel normal y no un pico. Para rendir el hurdle de 15%/a a 5 años hace falta ~$51/acción en 2031, o sea EBITDA ~$1,6B sobre ~$32B de ventas: el plan del Investor Day cumplido como caso central.
- Bull: Oscar se consolida como líder estructural del individual ACA y amplía el TAM vía ICHRA, sosteniendo ~5% de margen operativo mientras crece a doble dígito. El repliegue de competidores le deja cuota y poder de precio dentro del techo de MLR.
- Bear: El pool ACA se achica y empeora (verificación de ingresos, ID proofing, fin de los eAPTC) y el ajuste de riesgo se da vuelta como en 2025: dos años de pérdidas y terminal al margen de su único año rentable previo (2024). Es la vara real de la historia de Oscar, no un bear benigno.
- Falsador del analista: La ganancia operativa GAAP FY2027 (XBRL OperatingIncomeLoss) es menor a $300M (margen < ~1,5%; base $780M, guía >5%) (límite 2028-03-15)
- Red flags: dependencia_politica_publica[alta], ajuste_de_riesgo[alta], caja_atrapada_y_reaseguro[media], calidad_de_ganancia[media], dilucion[media], techo_regulatorio_de_margen[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle (EV de aseguradora: equity + deuda − caja libre del holding; el float regulado NO es caja) [7.0–9.0] · mid-cycle ebitda $500M · pérdida permanente si: El pool ACA se achica y empeora y el ajuste de riesgo se da vuelta: dos años de pérdidas, margen terminal de 2024 (~0,75%), EBITDA $155M a 8x → ~0,8x libro, $3,60/acción (−86%).
- Falsadores secundarios: Membresía efectuada al 31-mar-2027 < 2,2M Y MLR del 1T27 > 80% (límite 2027-05-15); Desarrollo desfavorable > $200M del ajuste de riesgo del año de beneficio 2026 al recibir el Summary Report de CMS (límite 2027-08-15)
- Checkpoint 12m: revenue $19,500M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Guía FY2027 (~9-feb-2027) y membresía efectuada post-inscripción 2027 (10-Q 1T27); después el Summary Report de ajuste de riesgo del año 2026 (~30-jun-2027). (~6m)
  · funded: Autofinanciado: exceso de capital estatutario ~$1,4B sobre el mínimo RBC, $359,9M en el holding y un revolver de $475M sin girar. | estrés: En el bear las pérdidas 2027-28 (~$0,9B) se absorben con el exceso de capital si sigue el reaseguro cuota-parte; si se retirara, la necesidad de capital adicional es de hasta ~$1,2B.
  · qué exige el precio (cualitativo): ~$1,0B de EBITDA sostenido (~5% de margen sobre ~$20B) para justificar el precio; para el hurdle de 15%/a, EBITDA 2031 ~$1,6B sobre ~$32B de ventas.
  · test de atraso: Si la mejora llega dos años tarde, el FCF distribuible acumulado cae ~$1,0B y el valor base baja a ~$24,8 (CAGR ~−0,5%); no hay emisión salvo que se retire el reaseguro cuota-parte.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; mid-cycle ebitda $500M SUPERA el récord histórico $89M de la serie — no es normalización sino expansión (revisar)

### LMND  [REVIEW]  (convicción analista 0.35)
- Negocio/posición: Aseguradora DTC growth (IA en underwriting); IFP $1.55B; pre-profit; financiada con deuda GC + SBC
- Valuación que exige el precio: EV ~$3.09B (corregido GC) ~2x IFP; exige IFP $3.6B 2029 + margen + EV/IFP estable
- Bull: Loss ratio mejora con IA + Car escala
- Bear: Crecimiento se estanca + loss ratio se deteriora + GC aprieta
- Falsador del analista: Gross loss ratio TTM > 75% (60% TTM hoy) (límite 2027-11-30)
- Red flags: ninguna
- Underwriting: arquetipo growth · métrica obligatoria EV/IFP (prima en vigor) [1.0–2.5] · mid-cycle ebitda $280M · pérdida permanente si: Crecimiento se estanca + loss ratio se deteriora + dependencia de GC → EBITDA $100M, EV/IFP 1.7x (piso real)
- Falsadores secundarios: adj EBITDA negativo FY2027 Y borrowings GC+Hannover > $500M (límite 2028-02-28); IFP crece < 20% en 2027 (límite 2028-02-28)
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 2/4
  · inflexión de valor: Primer adj EBITDA positivo (2027) + loss ratio estructural (~12m)
  · funded: Financiado con GC $231.6M + Hannover $250M facility + SBC | estrés: Dependencia de GC/Hannover crece con el marketing; capital estatutario respalda reservas
  · qué exige el precio (cualitativo): IFP ~$3.6B 2029 + margen adj EBITDA ~9% + EV/IFP no colapsa
  · test de atraso: No quiebra (hay capital) pero el equity se diluye si el profit se corre
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable; probabilidades DEFAULT (25/50/25 o 30/45/25) sin ancla de tasa base — son juicio, no frecuencia empírica; anclá a una tasa base (ciclos del sector / hit-rate de guías) o declaralo

### HIMS  [PASS]  (convicción analista 0.30)
- Negocio/posición: Telemedicina directa al consumidor por suscripción (2,79M suscriptores y ARPU $105/mes en el 3T26 [10-Q 3T26]): captura la relación con el cliente, no la molécula; en GLP-1 de marca el precio lo fijan Novo y Lilly, que también venden directo al mismo precio de autopago [PR Lilly, 6-nov-2026], y el núcleo (salud sexual/cabello) es genérico con switching cost bajo. El GP por suscriptor quedó plano (~$60/mes en 3T26 y 3T25, cálculo propio sobre el 10-Q) mientras el ARPU subió 30%: el crecimiento es pass-through de marca + M&A (Resto del Mundo +321% por Eucalyptus/Zava/YourBio) y los suscriptores cayeron en secuencia (2,891M → 2,788M), así que no se puede afirmar que gane cuota. Reinversión intensa (goodwill $278M → $1.111M) con ROIC incremental negativo en la foto: resultado operativo de +$105,6M (FY2025) a −$232,5M TTM.
- Valuación que exige el precio: A $13,25 (−66% desde el máximo de 52s) el EV real es ~$4.530M, no los $2.394M del pack (faltan convertibles por $1.402,5M y pasivos de adquisición por $733,9M): 1,58x ventas TTM, 17,9x adj EBITDA TTM y ~60x EBITDA post-SBC; P/E n/m (pérdida TTM). Para rendir 15%/año a 5 años el precio exige ~$600M de EBITDA post-SBC en FY2031 a 13x, es decir ventas de ~$7.500M (CAGR ~19%) con margen post-SBC de 8%; sostener ≥20% por 5 años lo logra ~12% de las empresas (gr_sales_20_5y).
- Bull: Se cumple aproximadamente el plan 2030 del management: escala internacional y nuevas categorías llevan las ventas a $7.000M en FY2031 con margen adj de 17% (post-SBC $950M), la nota 2030 se paga en caja y la 2032 convierte. Vale $53,86/acción a 15x post-SBC.
- Bear: La tesis falla: el pass-through de marca y los canales directos de Novo/Lilly dejan el margen en el piso de 2026, las ventas se estancan en ~$3.300M y la FTC impone remedios al modelo de suscripción. Con $1.424M de deuda neta real, la nota 2030 se refinancia con $600M de deuda cara y el equity queda en ~$0,20/acción (−99%).
- Falsador del analista: El gross profit GAAP FY2027 (XBRL GrossProfit del 10-K FY2027) es menor a $2.000M (base ~$2.128M; consenso de ventas FY2027 $3.850M × GM 57% ≈ $2.190M). (límite 2028-03-15)
- Red flags: deuda_fuera_del_pack[alta], calidad_del_flujo_factoring[alta], regulatorio_ftc_suscripcion[alta], regulatorio_glp1_compounding[media], guia_recortada[media], dilucion[media], gobernanza_partes_relacionadas[baja], calidad_datos_pack[media], brecha_informativa[baja]
- Underwriting: arquetipo compounder · métrica obligatoria crecimiento sostenible de ventas a 5 años (CAGR FY2026→FY2031) [0.06–0.14] · pérdida permanente si: Margen anclado al piso de 2026 (post-SBC ~2,4%) con ventas estancadas en ~$3.300M y $1.424M de deuda neta real (convertibles + pasivos de adquisición − liquidez): la nota 2030 se refinancia con $600M de deuda cara y el equity queda en ~$0,20 (−99%).
- Falsadores secundarios: Suscriptores al 30-jun-2027 < 2,65M Y ARPU mensual interanual < +10% (erosión de la base por los canales directos de los fabricantes). (límite 2027-08-15); Resolución de FTC/DOJ/FDA con remedio que restrinja el modelo de suscripción/cancelación o el compounding de GLP-1/péptidos, O pagos totales por litigios > $200M (vs previsión de $60M). (límite 2027-12-31); Liquidez < $250M Y revolver dispuesto > $100M, O la RPA no se renueva en jul-2027. (límite 2027-12-31)
- Checkpoint 12m: revenue $3,700M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: 2S27 con adj EBITDA ≥10% de las ventas, suscriptores creciendo de nuevo en secuencia y GP por suscriptor > $60/mes (10-Q 2T/3T27). (~11m)
  · funded: Liquidez $712,2M + revolver con $161M disponibles (vence 18-feb-2028, palanca ≤3,5x) cubren la base con un valle de liquidez de ~$316M a fin de 2027; la RPA de $400M no está comprometida y no se cuenta. | estrés: Si los $734M de pasivos de adquisición se pagan en caja y la RPA no se renueva, la liquidez cae a ~$0-100M a fin de 2027 sin mejora del FCF, y el covenant de palanca (~3,45x en la base contra 3,5x) puede cerrar el revolver justo entonces → pago en acciones (dilución) o deuda nueva.
  · qué exige el precio (cualitativo): Ventas de ~$7.500M en FY2031 (CAGR ~19%) con margen post-SBC de 8% a 13x; sostener ≥20% por 5 años lo logra ~12% de las empresas (gr_sales_20_5y).
  · test de atraso: Todo sale bien pero 2 años tarde: el EBITDA post-SBC de 2031 queda en $273M (nivel base de 2029) y la nota 2030 se refinancia con ~$650M de deuda → V ≈ $9,2 (−30% vs $13,25); el atraso choca con el vencimiento de 2030.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea

### ERO  [PASS]  (convicción analista 0.30)
- Negocio/posición: Productor de cobre en concentrado (más oro) 100% en Brasil: Caraíba (Bahía, ley en caída de 2,08% a 0,90% en cinco años), Tucumã (Pará, el activo de menor costo, ~50% del cobre de 9M26, hoy suspendido por SEMAS) y Xavantina (oro, con stream de Royal Gold), más la opción Furnas (60%, PEA con VAN8 US$2,0B a US$4,60/lb). Es tomador de precio: la renta depende de su posición en la curva de costos, que se erosiona en Caraíba. Cotiza 3,9-4,1x EV/EBITDA TTM vs Hudbay 6,3x y Taseko 9,9x; el descuento se explica por EBITDA de precio pico, Tucumã parada, oro de concentrado no recurrente y 0/3 años dentro de la guía.
- Valuación que exige el precio: Precio US$20,83 (−49% desde el máximo de 52s) y EV US$2.548,7M: 3,9x el Adj. EBITDA TTM récord (US$656,6M) pero ~6,9x mi EBITDA base 2027 (US$371M). Para rendir 15%/año a 3 años hace falta ~US$31,7/acción en 2029, es decir EBITDA ~US$600-620M a 5,5x con deuda neta ~0 (≈ el récord TTM): cobre ~US$5,40 sostenido, ~85 kt y Tucumã de vuelta rápido. E[V] US$20,49 (0,98x el precio): CAGR del valor esperado −0,5%/año y promedio ponderado de CAGR −7,9%/año contra un hurdle satélite de 15% → zona RECORTE (compra ≤ ~US$13,5).
- Bull: Tucumã vuelve ~feb-2027, los filtros y el eje Pilar entregan y Ero cumple su perspectiva (88 kt en 2029) con cobre a US$5,50/lb. EBITDA 2029 ~US$692M (por encima del récord TTM: es expansión, no normalización) a 6,5x y caja neta ~US$356M → ~US$44,90/acción.
- Bear: La interdicción se estira ~11 meses (precedente Alunorte en Pará), Tucumã vuelve restringido (25-28 kt) y el cobre vuelve a US$4,00/lb. EBITDA 2029 ~US$177M (bajo el piso histórico de US$183,5M por la ley menor) a 5,0x, con emisión de US$150M a ~US$11 y deuda neta ~US$499M → ~US$3,22/acción (−85%).
- Falsador del analista: Ingresos FY2027 < US$700M (base ~US$880M; bull ~US$1.108M; bear ~US$574M; consenso ~US$1.400M) (límite 2028-03-31)
- Red flags: regulatorio_licencia_tucuma[alta], precio_cobre_pico[alta], ejecucion_guia[media], geologia_costos[media], refinanciacion_covenants[media], oro_no_recurrente[media], fx_brl[baja], calidad_datos_pack[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle (cobre LT US$4,60/lb) [5.0–6.5] · mid-cycle ebitda $375M · pérdida permanente si: Interdicción larga de Tucumã + cobre a US$4,00/lb: EBITDA de valle ~US$177M con deuda neta ~US$499M → emisión dilutiva a ~US$11 y refinanciación cara de las notas 2030 (−85%).
- Falsadores secundarios: SEMAS no autorizó la reanudación de Tucumã al 2027-06-30 (límite 2027-06-30); Liquidez disponible < US$150M en algún cierre trimestral de 2027 Y revolving dispuesto > US$100M (límite 2027-12-31); Cobre LME promedio trimestral < US$9.500/t (US$4,31/lb) Y C1 consolidado > US$2,60/lb en algún trimestre de 2027 (límite 2027-12-31)
- Checkpoint 12m: revenue $880M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo ingenieria · tracción 4/4
  · inflexión de valor: Autorización de SEMAS para reanudar Tucumã y vuelta a ≥8 kt/trimestre (base ~2T27). (~4m)
  · funded: La parada del base se cubre con caja US$114,1M + revolving sin usar US$150,0M (liquidez US$264,1M), sin emisión. | estrés: Con Tucumã parado ~11 meses y cobre a US$4,00 (bear) el FCF acumulado es ~−US$275M, mayor que la liquidez: hacen falta equity ~US$150M + revolving ~US$100M, con el covenant de apalancamiento en riesgo en el valle.
  · qué exige el precio (cualitativo): Para 15%/año a 3 años hace falta ~US$31,7/acción en 2029: EBITDA ~US$600-620M a 5,5x con deuda neta ~0, ≈ el récord TTM. Con mis escenarios el precio implica P(bull) ~21%; el hurdle exigiría ~67%.
  · test de atraso: Tucumã reanuda 2T29: EBITDA 2027/28 ~US$225M/US$204M, FCF acumulado ~−US$158M y deuda neta 2029 ~US$532M sin emisión forzada → valor ~US$10/acción (−52%).
- ⓘ Observaciones del Verificador (no bloquean — contexto): c4: match NO confirma — la referencia del pack (2025-12-31) es anterior al último filing (2026-03-30); calibración bull (D3): ancla 'mega_proc_minerales' no verificada contra la fuente — informa, no gatea

### 0522.HK  [PASS]  (convicción analista 0.40)
- Negocio/posición: Equipos de back-end (SEMI: wire/die bond, flip chip, TCB, hybrid bonding, fotónica; 3T26 GM aj. 46,6%) y SMT para placas (GM 38,2%); venta transaccional y cíclica, clientes dispersos (top-5 ≈19%, 1S26) y China 42% del revenue. Es PARTICIPANTE del cuello TSV/TCB, no su dueño: lidera TCB chip-to-substrate según la empresa, pero TCB-HBM está postergado y en hybrid bonding el líder es Besi (TAM TCB >US$1,6B a 2028 vs ~US$2,5B de revenue del grupo). La caída de −67% es sectorial (KLIC −55%, Besi −58%, Hanmi −61% desde máximos) y el crecimiento actual es sobre todo del sector (bookings +138% con pull-ins); la ganancia de cuota de SMT (24%→31%) es declaración de la empresa.
- Valuación que exige el precio: A HK$79,5 (−67,5% desde HK$244,4): market cap HK$33,3B, EV pack HK$31,4B → EV/EBITDA 11,2x TTM, 9,2x FY26E, ~7,3x NTM; P/E 26x TTM HKFRS, ~11x 2027E consenso. Para 15%/año a 3 años exige un EBITDA FY2029 ≈HK$4,9B a 9x (≥ el récord ~HK$4,7B de 2021, es decir que el pico 2027 sea el nuevo normal); a retorno 0% descuenta ~HK$2,9B ≈ el promedio histórico.
- Bull: Super-ciclo de AI packaging: SMT cumple la meta 2027 y sigue creciendo, TCB gana HBM4/4E y C2S, fotónica/CPO escalan y hybrid bonding califica; EBITDA 2029 HK$7,0B (22,6%) a 10x → HK$187,1 (US$23,887).
- Bear: La tesis falla: el ciclo gira en 2027-28 (pull-ins y anticipos se revierten), TCB-HBM se pierde frente a hybrid bonding/coreanos y el EBITDA vuelve al piso real 2024-25 (~HK$1,2B); a 12x (lo que el mercado pagó sobre el valle en abr-2025) → HK$45,9 (US$5,863), −42%.
- Falsador del analista: Operating profit HKFRS (operating_income_loss) FY2027 < HK$2,8B (US$357.434.000): en el año que el consenso ve como el mejor del ciclo, el pico ya pasó (límite 2028-03-31)
- Red flags: ciclicidad_pull_in[alta], tcb_hbm_postergado[media], sustitucion_hybrid_bonding[media], exposicion_china[media], brecha_informativa[media], accionista_mayoritario[baja], datos_pack_segunda_clase[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [8.0–10.0] · mid-cycle ebitda $408M · pérdida permanente si: El auge 2026-27 resulta un pico inflado por pull-ins y TCB-HBM se pierde frente a hybrid bonding: el EBITDA vuelve al piso real 2024-25 (~HK$1,2B) y a 12x la acción vale ~HK$46 (−42%).
- Falsadores secundarios: Book-to-bill del grupo < 1,0 en DOS trimestres consecutivos de 2027 Y margen de segmento ajustado de SEMI < 15% (límite 2027-12-31); Al 2027-12-31 ASMPT no anunció una orden de volumen de TCB para HBM de un gran fabricante de memoria NI una calificación de hybrid bonding, mientras el HB de Besi/AMAT avanza en HBM (límite 2027-12-31); Revenue de SMT 2027 < US$1,3B O margen de segmento SMT 2027 < 15% (meta de la empresa: US$1,6B y 20%) (límite 2028-03-31)
- Checkpoint 12m: revenue $2,936M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 4/4
  · inflexión de valor: Que los bookings se sostengan tras el récord del 3T26 (resultados 4T26 y 1T27) y lleguen las órdenes de TCB para HBM4/4E. (~4m)
  · funded: Autofinanciada: flujo operativo 1S26 HK$727M y caja HK$5,88B al 30-jun-2026; no necesita capital externo. | estrés: Sin gap: repitiendo dos veces el peor FCF real (2025: −HK$0,46B) y repagando el sindicado (HK$2,25B), quedan ~HK$2,3B de caja sin emitir.
  · qué exige el precio (cualitativo): Para 15%/año a 3 años: EBITDA FY2029 ≈HK$4,9B a 9x (≥ el récord ~HK$4,7B de 2021); a retorno 0% descuenta ~HK$2,9B ≈ promedio histórico.
  · test de atraso: Aguanta (caja neta, autofinanciada); el costo es retorno: con el ciclo corrido 2 años el CAGR cae a ~0-5%.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c1: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c2: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c6: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c7: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado

### TMDX  [PASS]  (convicción analista 0.40)
- Negocio/posición: Perfusión normotérmica portátil multi-órgano (OCS, única con PMA de la FDA para hígado/corazón/pulmón) cobrada por caso, más el NOP en EE.UU. (procuración + logística aérea con 22 aviones); producto con margen bruto 79% y servicio 32% [10-Q 3T26]. Es en los hechos una franquicia de hígado: 79% del revenue de trasplantes del 9M26, con OrganOx (comprada por Terumo en oct-2025) y la perfusión regional normotérmica como contrafácticos [10-K FY2025]. La captura de valor viene de integrar dispositivo + servicio clínico + logística; no hay dato público de cuota por órgano 2026 y, según el call (agregador, no verificado), los casos de hígado/corazón crecieron 'modestamente' con donantes −6%, así que el +35% orgánico se apoya en servicio por caso. Reinvierte fuerte (I+D +77% en 9M26, Europa, campus de ~$575-615M) sin retorno visible aún en el margen.
- Valuación que exige el precio: A $97,37 el EV económico es $3.756M (incluye leasing del HQ $351,5M y notas $460M; el pack lo subestima por caja rancia y sin leasing): 5,2x ventas TTM, 29,6x EBITDA TTM ($126,9M), 22,2x EBITDA 2027 base, P/E ~63x TTM normalizado y ~41x sobre el EPS 2027 de consenso. Para rendir 0% a 5 años basta EBITDA 2031 ~$220M; para rendir 15%/año hace falta EBITDA 2031 ~$466M (ventas ~$1.790M, CAGR 18,4% a 26% de margen y 16x), cerca de la cohorte gr_sales_20_5y (~12%). Cotiza −35,9% bajo el máximo de 52 semanas.
- Bull: ENHANCE Part B y DENOVO cambian la adopción de corazón/pulmón, Europa NOP escala y riñón llega hacia 2030-31: ventas 2031 $1.850M (CAGR 19,2%), margen EBITDA 31% → EBITDA $573,5M, 20x → ~$296/acción (+24,9%/año).
- Bear: La tesis falla: la franquicia de hígado se estanca (Terumo/OrganOx, NRP, menos donantes) y los ensayos no mueven la adopción; ventas ~4%/año a $940M con margen EBITDA plano en el 17% actual → EBITDA $159,8M a 11x, refinanciando las notas con deuda a ~6,5% → ~$43/acción (−55,7%).
- Falsador del analista: Revenue FY2027 (XBRL Revenues del 10-K FY2027) menor a $845M (base $890M, bull $905M, bear $830M; consenso $903,9M). (límite 2028-03-15)
- Red flags: estructura_de_capital[alta], concentracion[alta], control_interno[media], brecha_informativa[media], litigio[baja]
- Underwriting: arquetipo compounder · métrica obligatoria Crecimiento de ventas sostenible 2026-31 (g_sost) [0.1–0.165] · pérdida permanente si: Si la franquicia de hígado se estanca (Terumo/OrganOx, NRP, menos donantes), el crecimiento cae a ~4%/año con margen EBITDA ~17%, el múltiplo comprime a ~11x y el equity queda detrás de ~$870M de obligaciones (notas $460M + HQ $374,6M + CIBC) → ~$43/acción (−56%).
- Falsadores secundarios: Operating income GAAP FY2027 (XBRL OperatingIncomeLoss) menor a $95M (base ~$119M, bear ~$93M, FY2026E ~$92M): crecimiento sin apalancamiento operativo. (límite 2028-03-15); Revenue de OCS Liver EE.UU. FY2027 crece menos de 8% a/a (desagregación por órgano del 10-K). (límite 2028-03-15); La refinanciación de las notas 2028 y/o la compra del HQ se fondean con emisión de acciones >8% del conteo antes del 2028-06-30. (límite 2028-06-30)
- Checkpoint 12m: revenue $890M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 4/4
  · inflexión de valor: Facturación de ENHANCE Heart Part B y DENOVO Lung desde 1T27 + lanzamiento del NOP en Italia/Países Bajos/Bélgica; riñón primer uso en humanos 2S27. (~6m)
  · funded: La operación se autofinancia (FCF TTM +$44,7M, caja $493M, sin revolver), pero el plan de capital (HQ ~$600M + notas $460M jun-2028) no está cubierto por flujo ni líneas comprometidas. | estrés: ~$500M antes de mediados de 2028; en el bear se refinancian las notas con deuda a ~6,5% (~$30M/año de interés).
  · qué exige el precio (cualitativo): 0%: EBITDA 2031 ~$220M; 15%/año: EBITDA 2031 ~$466M (ventas ~$1.790M, CAGR 18,4%) — tasa base gr_sales_20_5y ~12%.
  · test de atraso: Todo bien pero 2 años tarde: ventas 2031 ~$1.200M, margen EBITDA ~23% → EBITDA $276M a 15x → ~$110/acción (+2,6%/año); sobrevive refinanciando ~$460M en 2028, el costo es interés/dilución.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado

### HROW  [PASS]  (convicción analista 0.30)
- Negocio/posición: Specialty pharma oftálmica de EE.UU. que licencia/compra productos ya aprobados (VEVYE de Novaliq, IHEEZO, TRIESENCE, TYRVAYA de Viatris, biosimilares de Samsung) y los empuja con su fuerza de ventas, más un compounding (ImprimisRx) en caída (−29% 9M). Captura el margen de comercialización (GM 71–75%), no la renta de la IP: el poder lo tienen los payers (GTN) y los licenciantes. Normalizado a la escala actual (FY26E $345M × margen récord 22,7%) vale ~$14,8/acción: ~60% del precio es crecimiento futuro.
- Valuación que exige el precio: EV pro forma ~$1.651M (caja post-TYRVAYA ~$50M): ~52x Adj EBITDA TTM ($31,5M), ~40x 2026E y ~22x mi 2027E; 5,4x revenue TTM; P/E n/m (pérdida TTM −$28,5M). Para rendir 15%/año a 5 años el precio exige ~$75/acción en 2031 → Adj EBITDA 2031 de ~$313M a 10x (~$261M a 12x), es decir ~el bull (revenue ~$860M con 32% de margen), no el base.
- Bull: VEVYE convierte la cobertura nueva (10M+ vidas desde ene-2027) en precio neto, OPUVIZ y G-MELT lanzan bien y el SG&A deja de escalar: revenue 2031 $860M (CAGR 20%) con 32% de margen Adj EBITDA.
- Bear: La tesis falla: la disputa con el licenciante de VEVYE fuerza desinvertir TYRVAYA o peores términos, el GTN no mejora, biosimilares flojos, G-MELT con CRL; revenue se estanca en ~$430M con el margen de piso de 2026 (~12–14%) y $300M de notas al 8,625% se comen el equity.
- Falsador del analista: Operating income GAAP FY2027 (XBRL OperatingIncomeLoss, 10-K) < $10M (base ~$32M, bull ~$51M, bear ~$5M; FY2025 real $30,5M): la tesis de apalancamiento operativo queda refutada. (límite 2028-03-31)
- Red flags: licencia_vevye[alta], credibilidad_guia[alta], apalancamiento[alta], calidad_revenue[media], regulatorio_fda[media], contingentes_caja[media], brecha_informativa[media]
- Underwriting: arquetipo compounder · métrica obligatoria g sostenible de ventas a 5 años (CAGR revenue 2026→2031) [0.08–0.2] · mid-cycle ebitda $78M · pérdida permanente si: El crecimiento no se convierte en margen (GTN, SG&A que escala, disputa de licencia de VEVYE) y $300M de notas al 8,625% absorben el EV en el refinanciamiento de 2030: Adj EBITDA $60M × 10x ≈ EV $600M contra deuda neta ~$182M.
- Falsadores secundarios: Revenue FY2027 < $400M (base $445M; bear $395M; mínimo del consenso de mar-2026 $464M). (límite 2028-03-31); El licenciante de VEVYE no acepta TYRVAYA y Harrow desinvierte TYRVAYA o acepta peores términos económicos de VEVYE, o la licencia se termina. (límite 2027-12-31); Cuentas por cobrar > 1,7x el revenue del trimestre en DOS trimestres de 2027 (hoy 1,56x; dic-25 1,24x). (límite 2027-12-31)
- Checkpoint 12m: revenue $445M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 3/4
  · inflexión de valor: FY2026/guía 2027 (mar-2027): 4T ≥ $136M con Adj EBITDA > $33M y la cobertura nueva de VEVYE convirtiendo en precio neto; después la decisión FDA de G-MELT. (~3m)
  · funded: Inflexiones comerciales: caja pro forma ~$50M + operación. El pago de $87,2M a Melt al aprobarse NO tiene financiación comprometida (revolver $40M condicionado a FCCR mensual ≥1,10x). | estrés: Bear 2027: Adj EBITDA ~$47M − cupón $25,9M − capex/WC ~$13M → FCF ~+$9M; sin insolvencia antes de 2030, pero el refi de $300M en 2030 a ~5x deuda/EBITDA exige cupón ~11% o equity.
  · qué exige el precio (cualitativo): Adj EBITDA 2031 ~$313M a 10x (~$261M a 12x) para 15%/año; g de ventas exigido ~22% vs sostenible 8–20%.
  · test de atraso: Todo bien pero 2 años tarde: Adj EBITDA 2027–28 ~$45–55M → FCF ~0 con el cupón; Melt y el refi 2030 con deuda cara/emisión → valor 2031 ~$30/acción (sin quiebra; costo = dilución/interés).
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea; mid-cycle ebitda $78M SUPERA el récord histórico $32M de la serie — no es normalización sino expansión (revisar)

### INTR  [PASS]  (convicción analista 0.42)
- Negocio/posición: Banco digital brasileño (46,8M clientes, 27,1M activos; 3T26) controlado por la familia Menin (Clase B ~78% de los votos, 20-F). Gana por spread con fondeo barato (costo 70% del CDI, earnings release 3T26) sobre una cartera ampliada de R$58,1B (+25% a/a) sesgada a crédito garantizado, más fees (22% del ingreso). La escala ya se ve en la eficiencia (62,4% en 1T23 → 41,9% en 3T26) y en el ROE (0,7% → 15,8%), pero un ROE ~16% apenas supera la Selic de 13,75%: Itaú (~21-22%) y Nubank (~28%) ganan bastante más que su costo de capital (agregadores, vigencia no comprobada). Ventaja de fondeo y costo de servir, no un moat exclusivo; el crédito garantizado digital (consignado privado) atrae a todos los competidores.
- Valuación que exige el precio: A $4,045 (R$22,85 a 5,65; −61% desde $10,36) cotiza a P/B 0,91x, P/E TTM 6,2x y ~5,1x el EPS 2027 de consenso ($0,79); EV/EBITDA no aplica a un banco. Para rendir 15%/año a 3 años hace falta ≥$6,15 de valor total a fin de 2029; un escenario de estancamiento (utilidad R$2,3B, P/E 5x, USD/BRL 6,5) vale ~$4,2, que es lo que descuenta el precio. Métrica del puente: UTILIDAD NETA atribuible en USD (cargada en el campo 'ebitda' porque el schema no tiene métrica de equity) × P/E; la deuda neta del pack se neutraliza (funding bancario).
- Bull: El ROE sube a ~21% en 2029 (consignado privado y tarjeta maduran con mora controlada, Selic baja, apalancamiento 11x) con BRL estable y re-rating a 8,5x utilidad (P/B 1,6x, aún debajo de Itaú).
- Bear: Crisis fiscal-cambiaria post-elección + deterioro del crédito nuevo: costo del riesgo 7,5-8%, ROE ~7,6% en 2029, P/B 0,55x y USD/BRL 7,5; sin emisión porque la utilidad sigue positiva.
- Falsador del analista: ROE anualizado reportado < 14% en DOS trimestres consecutivos, medido hasta los resultados 4T27 (15,8% hoy): el banco deja de ganar su costo de capital (límite 2028-02-28)
- Red flags: riesgo_pais_cambiario[alta], calidad_crediticia[alta], gobierno_corporativo[media], flujo_vendedor_tecnico[baja], brecha_informativa[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria P/B justificado por ROE normalizado ((ROE-g)/(Ke-g)) [0.7–1.0] · pérdida permanente si: Crisis fiscal-cambiaria brasileña + cosecha de crédito nuevo que lleva el costo del riesgo a 7,5-8%: ROE ~7%, P/B ~0,55x y USD/BRL 7,5 → ~$2,26 (−44%) sin necesidad de emisión.
- Falsadores secundarios: Costo del riesgo all-in > 7,0% en dos trimestres consecutivos (5,9% hoy) (límite 2027-12-31); Emisión de acciones comunes (no planes de incentivo) para recomponer capital (límite 2028-12-31); USD/BRL > 7,0 Y Selic > 15% simultáneamente (crisis país) (límite 2027-12-31)
- Checkpoint 12m: utilidad_neta $345M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: ROE durable ≥18% con mora >90 días bajando desde 5,3% (resultados 4T26-2T27) (~8m)
  · funded: Autofinanciado en capital común: retiene ~80% de la utilidad, Basilea 15,6% + exceso de R$2,6B en la holding + R$650M de deuda subordinada emitida en 2026. | estrés: Sin brecha: la utilidad antes de provisiones (~R$5,5B/año) cubre un costo del riesgo de hasta ~9% antes de dar pérdida; holgura de ~5pp sobre el mínimo regulatorio (~10,5%, no verificado).
  · qué exige el precio (cualitativo): El precio ≈ ROE estancado ~15%, P/E 5x y USD/BRL 6,5 (~1%/año); el hurdle de 15% exige ≥$6,15 a fin de 2029 (base $6,61).
  · test de atraso: El base ya asume ROE estancado ~17% (no el 26-30% de la dirección); si la mejora llega 2 años tarde el retorno esperado baja ~1-2pp a ~15%, sin riesgo de solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado

### SHMD  [REVIEW]  (convicción analista 0.25)
- Negocio/posición: Fabricante alemán, controlado por la familia Schmid (~48%), de líneas de proceso húmedo para PCB (HDI/mSAP), sustratos de IC y de vidrio; el capex de placas para servidores IA llevó los pedidos 9M-26 a €111,7M y el backlog a €96,8M. La captura de valor es baja: margen bruto 20-24% contra 35% en el récord de 2022, con el poder de precio en clientes asiáticos concentrados (diez mayores ~60%) y competencia de Atotech/MKSI y fabricantes chinos.
- Valuación que exige el precio: EV ~$188M (63,8M acciones a $2,31 + deuda neta ~$40M con convertibles y arrendamientos; el pack dice $234M con deuda y caja mal mapeadas): ~1,75x ventas FY26e, ~23x el EBITDA de la guía FY26 y ~11,7x mi EBITDA FY27. Para rendir 20%/año a 3 años exige EBITDA FY29 ~€31,7M a 9x (margen ~20% sobre €155M, el récord de 2022 sobre un revenue 63% mayor); al 0% descuenta ~€18M, que es aproximadamente mi base.
- Bull: SCHMID se vuelve proveedor clave de la ola de sustratos IA/vidrio: revenue €215M y margen EBITDA 18% en FY29, con las notas 2029 convirtiendo caro.
- Bear: El capex de placas IA entra en digestión en 2028 y la competencia china aprieta: vuelve al piso real de 2024-25 (revenue €75M, EBITDA ~€2M) con dilución por SEPA, XJ y convertibles cerca del piso.
- Falsador del analista: Revenue FY2027 < $128M (≈€120M a EURUSD 1,07): la ola de pedidos no se convirtió en ventas (límite 2028-04-30)
- Red flags: dilucion_masiva[alta], convertibles_a_vwap_con_descuento[alta], proteccion_de_precio_xj_harbour[media], recorte_de_guia[media], material_weakness[media], partes_relacionadas_y_control_familiar[media], concentracion_clientes_y_china[media], liquidez_2025_tensionada[media], brecha_informativa[media]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [7.0–10.0] · mid-cycle ebitda $14M · pérdida permanente si: El ciclo de capex de PCB/sustratos gira y el revenue vuelve a ~€75M con EBITDA ~0 (piso 2024-25) mientras convertibles a VWAP (piso $1,93), SEPA y la protección de XJ diluyen → ~$0,80 (−65%)
- Falsadores secundarios: Margen EBITDA ajustado FY2027 < 8% aunque el revenue supere €120M (límite 2028-04-30); Acciones en circulación sin earn-out > 82.000.000 antes del 2027-12-31 (límite 2027-12-31); Emisión primaria nueva > $15M o compensación en acciones a XJ Harbour antes del 2027-11-30 (límite 2027-11-30)
- Checkpoint 12m: revenue $144M al 2027-12-31
- INVERTIBILIDAD [especulativa] · riesgo escala · tracción 4/4
  · inflexión de valor: Margen EBITDA ajustado de H2-2026 en el 20-F FY26 y conversión del backlog (€96,8M + Q4) en revenue FY27 ≥€120M sin emisión nueva (~4m)
  · funded: Caja €18,3M (31-ago) + préstamos chinos hasta €20M (campus) + SEPA con 3,51M acciones registradas (~$8M); sin revolver. Cubre el base (FCF FY27 ≈ −$4M), sin colchón para el bear | estrés: Bear: quema ~$14M en 3 años + muro de las notas 2029 (~$22,6M en ene-2029) si el precio queda bajo $1,93 → gap ~$10-25M a cubrir con familia/SEPA/emisión
  · qué exige el precio (cualitativo): 20%/año a 3a exige EBITDA FY29 ~€31,7M a 9x (margen ~20% sobre €155M ≈ récord 2022 sobre un revenue 63% mayor); al 0% descuenta ~€18M ≈ el base. Sostener ≥20% CAGR de ventas 3 años: ~22% de las empresas
  · test de atraso: 2 años tarde: EBITDA FY29 ~€13M → ~$1,44/acción (−38%); el muro de las notas 2029 llega antes de la caja → +15-25% de dilución. Caja ~$20M + SEPA ~$8M cubren ~2 años de quema bear; sin covenants de mantenimiento encontrados
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea

### BELFB  [REVIEW]  (convicción analista 0.40)
- Negocio/posición: Componentes electrónicos (magnetics/power/connectivity) para defensa/datacenter; GM 41%; dual-class; Enercon 100%
- Valuación que exige el precio: EV ~$3.0B ~14.5x EBITDA (el más caro del set); exige EBITDA $290M a 13x para 15%/a
- Bull: Defensa+datacenter aceleran, margen 26%
- Bear: Ciclo gira + margen revierte a 19-20%
- Falsador del analista: Gross margin < 38% en dos trimestres consecutivos (40.9% hoy) (límite 2027-11-30)
- Red flags: ninguna
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [8.0–12.0] · mid-cycle ebitda $190M · pérdida permanente si: Ciclo de componentes + reversión de margen a 19-20% → EBITDA $150M, 11x (peor valuación real)
- Falsadores secundarios: revenue defensa+datacenter no crece Y Adj EBITDA margin < 21% (límite 2028-02-28)
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 3/4
  · inflexión de valor: Mix defensa/datacenter power + integración Enercon (~12m)
  · funded: Net cash + FCF+ tras la emisión mayo-2026 | estrés: Sin gap; net cash
  · qué exige el precio (cualitativo): EBITDA terminal ~$290M a 13x para 15%/a — exigente a 14.5x actual
  · test de atraso: Aguanta holgado (net cash, FCF+)
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable; mid-cycle ebitda $190M SUPERA el récord histórico $138M de la serie — no es normalización sino expansión (revisar)

### NRG  [REVIEW]  (convicción analista 0.40)
- Negocio/posición: NRG es un integrado retail + generación (ERCOT y PJM): Reliant/Direct Energy/Green Mountain, Smart Home (Vivint) y una flota térmica a gas ampliada con el portafolio de LS Power (~13 GW; términos de la compra de memoria, no verificados en este turno). El retail le da salida a la generación y la generación cubre el suministro retail en picos de escasez (modelo self-hedged, igual que el comparable directo VST, que además tiene nuclear y contratos con hyperscalers). La ventaja es cíclica, no estructural: el gas se puede construir en 3-5 años, y la flota 100% gas sin contratos de data center firmados captura menos prima que CEG/TLN/VST. ROIC incremental: desconocido; posición relativa frente al sector no determinable con la evidencia leída.
- Valuación que exige el precio: A $107,15 (cap $22,5B; EV $43,2B, ~$43,9B con preferidas) el mercado paga 7,5x EBITDA ajustada guiada 2027 (punto medio $5,75B), 9,6x TTM con proxy GAAP (distorsionado por MtM), P/E NTM 11,8x y P/FCFbG 7,1x (14,0%); FCF yield GAAP ~3,1–3,4%. Está −43,6% del máximo 52s ($189,96) y +34,5% sobre el mínimo ($79,65). Descuenta que la EBITDA 2027 no sea sostenible o que el FCFbG (~$3B) no llegue como caja al accionista; queda bajo el 8x que pagó LS Power. Calculadoras T*/burden: no provistas en el memo.
- Bull: El gas de Texas/PJM se vuelve infraestructura de IA: el proyecto de 1,2 GW 'Bring Your Own Power' opera con contrato premium (~$0,35–0,4B de EBITDA), más carga ERCOT y precios de capacidad PJM sostenidos llevan la EBITDA ex-venta a $6,7B en 2029 y el múltiplo vuelve a 9,5x; el apalancamiento cae a 2,6x.
- Bear: La tesis falla por reversión del ciclo mayorista y apalancamiento: desde 2028 caen los precios de capacidad PJM (~$330 a ~$100/MW-día sobre ~8 GW, −$0,67B), se comprimen spark spreads ERCOT (−$0,4B) y el margen retail (−$0,2B); NRG igual ejecuta $3B de recompras a ~$100 y la deuda neta/EBITDA llega a 4,75x, con el covenant del revolver potencialmente restrictivo en el valle.
- Falsador del analista: EBITDA ajustada FY2028 reportada de NRG < $5.000M (el base exige $5,40B; el bear $4,50B). Hoy no se dispara: guía 2027 es $5,5–6,0B. (límite 2029-03-01)
- Red flags: brecha_informativa[alta], conversion_fcf[alta], apalancamiento[media], ciberseguridad[media], evento_no_leido[media], regulatorio[media], goodwill_cambio_ceo[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EBITDA mid-cycle (perímetro actual) × EV/EBITDA 7–8,5x [4600000000.0–5400000000.0] · mid-cycle ebitda $5,000M · pérdida permanente si: Reversión del ciclo mayorista (capacidad PJM, spark spreads) con EBITDA de ~$4,0B y deuda neta/EBITDA de 4,75x, tras recomprar acciones a ~$100 con deuda, deja el equity en ~$45/acción. ⚠ underwriting INCOMPLETE (no sizar grande sobre esto)
- Falsadores secundarios: FCF GAAP (OCF − capex) de FY2027 por debajo del 40% del FCFbG reportado y además deuda neta que no baja de $19B tras cobrar la venta. (límite 2028-03-01)
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 2/4
  · inflexión de valor: Cierre de la venta a LS Power (comprador pagando 8x, HSR aprobado) y proyecto de 1,2 GW 'en plazo' (contraparte y contrato no verificados). (~7m)
  · funded: Autofinanciado por FCFbG y venta ($3,8B netos, comprometida pero no cobrada); sin ATM ni emisión. Caja $148M, revolver no verificado. | estrés: Si la venta no cierra y llega el bear: FCF 2027 $1,3B − dividendos $0,42B − vencimientos $1,08B ≈ −$0,2B, cubierto por revolver; covenant springing (umbral no verificado) podría restringir la línea en el valle. Palanca: cortar recompras/dividendos.
  · qué exige el precio (cualitativo): A $107 el precio exige que la EBITDA ajustada ~$5,0–5,5B se sostenga a ~7,5–8x y que el FCFbG convierta en caja; mi mid-cycle ($5,0B × 8x, balance actual) da $88,8 y con balance base 2029 $129,5. Tasa base: bull exige margin_expand_5y (~20%).
  · test de atraso: Si el 1,2 GW y los contratos se corren más allá de 2029, el bull pierde ~$0,4B de EBITDA y baja de $274 a ~$251; el base casi no cambia. Mi mid-cycle ($5,0B) está sobre el récord proxy ($4,126M) y el base 2029 ($5,56B) sobre mi mid-cycle: los escenarios son algo optimistas.
- ⓘ Observaciones del Verificador (no bloquean — contexto): C5: match NO confirma — la referencia del pack (2026-05-06) es anterior al último filing (2026-11-09); central C7: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central C8: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; no-central C9 sin procedencia; calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; mid-cycle ebitda $5,000M SUPERA el récord histórico $4,126M de la serie — no es normalización sino expansión (revisar)

### POWL  [PASS]  (convicción analista 0.30)
- Negocio/posición: Powell diseña e integra equipos eléctricos de media y alta tensión a medida (e-houses, switchgear, subestaciones) por proyecto de 12-36 meses con anticipos; gana por ingeniería, integración y certeza de plazo, con una ventaja real pero acotada (reputación + capacidad en Houston, no estándar propietario) y oferta que responde (nave de 275.000 sq ft en Q3 FY27, expansión de los grandes). Backlog récord $2.700M (2,15x ventas FY26 de $1.256M); ≥$1,0B de los $2.573M de pedidos FY26 fueron megapedidos (sin ellos ~$1,4–1,6B/año). EBITDA FY26 $274M (21,8%) es un pico con apoyo estructural parcial; mi mid-cycle es $216M (promedio 8 años $105M, récord $274M). EV $5.223M = 24,2x mid-cycle y 19,1x EBITDA TTM; comparables (NVT, Eaton, Vertiv, Hubbell) con múltiplos NO verificados a dic-2026. FCF FY26 de $415M inflado ~$195M por anticipos reversibles; FCF normalizado ~$212M.
- Valuación que exige el precio: EV $5.223M: 19,1x EBITDA TTM ($274M), 24,2x mi mid-cycle ($216M), 16,4x y P/E 23,3x sobre mi FY27 base (EBITDA $318M, EPS ~$7,17); P/E TTM 27,6x. Para retorno 0% a dic-2029 el EBITDA FY29 debe ser $353M a 13x; para 12% $545M a 13x (~30% sobre el récord FY26 y sostenido). El valor esperado de mis escenarios ($162 a dic-2029) rinde −1,0% anual y queda 36% sobre mi propia normalización ($118,8 a dic-2029).
- Bull: Los megapedidos continúan (generación behind-the-meter para AI, FIDs de LNG, subestaciones de utilities), la nueva nave acelera producción y los pedidos se sostienen en $2,4–2,5B/año. Ventas $1,65B→$2,0B→$2,3B, margen EBITDA ~22%, EBITDA FY29 $506M; a 16x más caja $2,07B ≈ $274,8/acción (+64,7%).
- Bear: Se enfría el boom de energía para data centers y termina el ciclo LNG; llega capacidad de los grandes y el precio se normaliza; se cancela/difiere un megapedido de ~$400M (un solo cliente). Ventas $1,40B→$1,15B→$0,90B, margen EBITDA 18%→11%→6%, EBITDA FY29 $54M; a 12x más caja $989M ≈ $44,2/acción (−73,5%).
- Falsador del analista: El backlog reportado en el 10-K FY27 (al 30-sep-2027) queda por debajo de $2.300M (base $2.750M, bull $3.450M, bear $2.100M). (límite 2027-12-15)
- Red flags: concentracion_megapedidos[alta], capital_de_trabajo_reversible[alta], calidad_margen[media], patron_resultados_bajo_consenso[media], venta_insiders[media], brecha_informativa[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EBITDA mid-cycle (USD); a 13x = $90–112/acción hoy, punto $101 [188000000.0–247000000.0] · mid-cycle ebitda $216M · pérdida permanente si: Que el pico de pedidos de FY26 (≥40% megapedidos) resulte cíclico y el EBITDA revierta hacia $54–216M mientras se paga 19–24x, comprimiendo el múltiplo a 12–13x sin red de recompra o balance deficiente (el balance es sólido: pérdida por valuación/ciclo, no solvencia). ⚠ underwriting INCOMPLETE (no sizar grande sobre esto)
- Falsadores secundarios: Margen bruto FY27 < 27% con ventas FY27 > $1,5B (volumen sin rentabilidad por precio o costo laboral); compuesto, no reducible a una métrica. (límite 2027-12-15)
- Checkpoint 12m: revenue $1,550M al 2027-09-30
- INVERTIBILIDAD [watchlist] · riesgo comercial · tracción 4/4
  · inflexión de valor: Si el pico de pedidos FY26 se vuelve meseta: pedidos y backlog Q1/Q2 FY27 y margen bruto ex cierres (~30%). (~5m)
  · funded: Totalmente financiado con caja propia ($861M) y anticipos; sin deuda, ATM ni emisión. Línea de crédito/surety no verificada. | estrés: En el bear la caja mínima es ~$950M (FCF −$6M en FY28); sin brecha de financiamiento.
  · qué exige el precio (cualitativo): EBITDA FY29 ≥$353M a 13x para 0% y ≥$545M a 13x para 12% (~30% sobre el récord FY26 y sostenido).
  · test de atraso: Si el bull llega con 2 años de atraso (FY31), a dic-2029 POWL vale ~$190/acción (~4–5% anual): sin riesgo de solvencia, costo de oportunidad.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central C8: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea

### AG1.DE  [REVIEW]  (convicción analista 0.40)
- Negocio/posición: Plataforma de autos usados más grande de Europa: compra a particulares (C2B, ~760 sucursales) y revende a 54k+ dealers (Merchant, margen adj 3,9% en 9M26) y a consumidores online (Autohero/Retail, todavía en pérdida: −0,8% en 3T26), con financiación cautiva fondeada por ABS sin recurso. La ventaja es de escala, datos de precio (6M+ transacciones) y logística pan-europea en un mercado de €700B fragmentado (cuota 3,1%, top-20 dealers <6% [CME jun-2026]); no hay cuello ni poder de precio. El EBITDA/unidad Merchant saltó de €58-82 (2022-23) a €378 (3T26) y el grupo fue negativo 7 de 9 años: el crecimiento es cuota en un mercado que crece ~2%, y la pregunta es si el margen es estructural o cíclico (precios de usados −6,3% YoY, nov-26). Reinversión casi sin capex; consume tramos propios de ABS; ROIC incremental 2024→TTM ~39-65%, medido en un upswing.
- Valuación que exige el precio: A €14,99 (−51,7% desde el máximo) el EV corporativo es €2.725M: el ABS de €1.635M es sin recurso y está calzado contra inventario y cartera, así que no es deuda corporativa (el pack lo cuenta). Caja neta corporativa €603,7M. Múltiplos: 11,4x adj EBITDA TTM, 12,8x post-floorplan, ~9,2x NTM, P/E TTM 33x. Para rendir 15%/año a 4 años con salida 11x, el precio exige EBITDA post-floorplan 2030 ≈ €441M (CAGR ~17% desde ~€236M 2026E); mi base da €478M.
- Bull: Se cumplen los milestones de la empresa hacia 2030: Merchant +12%/año a €420/u (1,33M unidades) y Retail +25%/año a +€700/u. Adj EBITDA €779M (margen 4,6%), EBITDA post-floorplan €736,9M a 13x → ~€46,86 ($50,17).
- Bear: El salto de margen resulta cíclico: la deflación de usados persiste, los portales compiten por la oferta y Merchant vuelve a €167/u (el promedio 2021-25, que incluye los valles de 2022-23) con +3%/año, mientras Retail sigue en −€410/u. EBITDA post-FP €88,9M a 9x + caja €736M → ~€6,65 ($7,12), −56%; más duro que el peor valle real (0,079x vs ~0,10x ventas en dic-2023).
- Falsador del analista: EBIT IFRS (operating_income_loss) FY2027 < €150M (≈$160,6M al fx del pack): el apalancamiento operativo murió con +8-10% de unidades (límite 2028-03-31)
- Red flags: ciclo_precios_usados[alta], desaceleracion[media], refinanciacion_abs[media], senal_mercado[media], brecha_datos_pack[media]
- Underwriting: arquetipo compounder · métrica obligatoria incremental_roic [0.39–0.65] · pérdida permanente si: El salto de margen 2024-26 resulta cíclico (la deflación de usados comprime el GPU como en 2022-23) y el crecimiento se frena: el EBITDA post-FP vuelve a ~€90M, el mercado paga ~0,08x ventas → ~€6,65/acción (−56%)
- Falsadores secundarios: GPU Merchant < €900 en dos trimestres consecutivos Y AUTO1 Group Price Index YoY < −5% (compresión cíclica confirmada) (límite 2027-12-31); Unidades Merchant YoY < +5% en dos trimestres consecutivos de 2027 (se frenó la toma de cuota; el base exige ~+8%) (límite 2027-12-31); Una facility ABS clave (merchant ene-2027 / inventario nov-2027) no se renueva antes del fin de su revolving period (límite 2027-11-30)
- Checkpoint 12m: revenue $11,321M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: FY2027 con Retail en break-even anual y Merchant ≥€350/u con unidades +8-10% → adj EBITDA ≥€300M; antes, la guía 2027 del 24-feb-2027 (~14m)
  · funded: Autofinanciada: caja €707M, sin deuda corporativa ni emisiones desde el IPO; activos fondeados con ABS sin recurso (~€680M sin usar en inventario) | estrés: Un shock tipo 2022 da ~−€11M/año antes de liberar capital de trabajo → sin riesgo de solvencia. El riesgo es de ACCESO: sin la facility de inventario habría que fondear €878M de inventario con €707M de caja
  · qué exige el precio (cualitativo): Para 15%/año a 4 años: EBITDA post-FP 2030 ≈ €441M (CAGR ~17%) a 11x; el base da €478M, el bear €89M
  · test de atraso: Si el base llega 2 años tarde (EBITDA 2030 = base 2028), el E[V] baja a €18,49 → ~5,4%/año: sin pérdida permanente ni necesidad de capital, pero muy bajo el hurdle
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c1: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c2: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c3: fuente NO primaria (company_statement) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado

### 3445.T  [PASS]  (convicción analista 0.35)
- Negocio/posición: Holding operativo: (1) wafer reclaim 100% propio, #1 mundial ~31% [estimación de la empresa sobre SEMI, 2026, vigencia no comprobada], margen operativo 34-40,6% en 2016-25 y una sola caída de ventas (2019), ROA pre-impuesto ~31%; (2) prime wafers en China vía GRITEK (STAR 688432), del que RST tiene 39,1% económico — cíclico, con presión de precio y subsidios; (3) equipos/materiales/energía de bajo margen. La ventaja real es la escala y calidad en reclaim; la oferta responde (capacidad china/taiwanesa) mientras RST suma +70% de capacidad a 2028; ROIC grupo 10,8% vs WACC 9,0%.
- Valuación que exige el precio: Precio ¥4.340 (−49,8% desde ¥8.650 del 8-jul-2026, movimiento que acompañó al pico y caída de GRITEK). El EV/ventas 0,32x del pack es un artefacto: con minoritarios (¥93,0B) y la deuda completa el EV consolidado es ~¥129,4B (5,9x EBITDA TTM); en base atribuible ~¥71,4B = 4,5x EBITDA atribuible ¥16,0B; P/E TTM 10,9x. Para 15%/año a 3 años hace falta EBITDA atribuible 2029 ~¥30B a 5x (+88%), más que el bull.
- Bull: El reclaim llena rápido la capacidad nueva (Corea, fabs de IA) con ASP en alza y GRITEK capitaliza epi/FZ; el mercado re-ratea a 7x EBITDA atribuible.
- Bear: La tesis falla: la capacidad +70% choca con la expansión china/taiwanesa de reclaim, el 8" chino sigue en guerra de precios y SGRS pierde; el capex ya comprometido consume caja.
- Falsador del analista: Operating income consolidado FY2027 < ¥10.000M (≈ $61,82M): el camino base/bull queda descartado (límite 2028-02-29)
- Red flags: estructura_holding_minoritarios[alta], carga_sgrs_post_reorganizacion[media], capital_allocation_mna[media], gobierno_concentrado[media], datos_pack_ev_deuda[media], brecha_informativa[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA atribuible mid-cycle [3.5–5.5] · mid-cycle ebitda $93M · pérdida permanente si: La capacidad +70% de reclaim entra en un mercado sobreofertado por la expansión china y el prime chino sigue en guerra de precios con SGRS en pérdida: EBITDA atribuible ¥12,6B a 3,5x → ~¥2.526/acción (−42%), mientras el valor de mercado de GRITEK sigue fuera del alcance del minoritario de RST
- Falsadores secundarios: OI del segmento wafer reclaim FY2027 < ¥10.000M (TTM ¥10,4B; base ¥11,0B; bear ~¥8,0B) (límite 2028-02-29); El control conjunto de RST en GRITEK cae bajo 50% O RST cede caja/activos a partes relacionadas (BGRS/Ho) sin contraprestación de mercado (límite 2027-12-31)
- Checkpoint 12m: revenue $556M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Utilización y margen del segmento reclaim con Sanbongi P7 + Tainan P2 en rampa (FY2027) y el plan a 3 años de feb-2027 (con SGRS consolidado) (~14m)
  · funded: Capex comprometido cubierto por caja neta atribuible (~¥44B) + deuda bancaria japonesa; no requiere emisión | estrés: Con 2 años de atraso la caja propia de la matriz (~¥19B) se agota hacia 2028 → necesita ~¥15-25B de deuda bancaria o vender GRITEK (margen chico por el control a 51,2%)
  · qué exige el precio (cualitativo): Para 15%/año a 3 años a 5,0x hace falta EBITDA atribuible 2029 ~¥30B (+88% vs TTM, ~23%/año) — más que el bull; a 6x, ¥25B; o monetizar GRITEK
  · test de atraso: Si la demanda llena la capacidad 2 años más tarde: OI de reclaim plano ~¥10B, FCF atribuible −¥8B/año hasta 2028, caja neta atribuible ¥44B → ~¥15-20B; sin riesgo de solvencia, valor estancado ~¥3.500-4.000/acción y deuda en la matriz
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c4: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c5: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c6: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c7: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_3y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base gr_sales_20_3y (22%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 25% = juicio fundamentado; ajuste de balance 'Porción de los minoritarios (60,9%) de la caja neta de GRITEK (caja RM' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda; ajuste de balance 'Deuda con intereses que el pack no cuenta: ¥19.869M reportados (corrie' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda

### CENX  [PASS]  (convicción analista 0.30)
- Negocio/posición: Productor commodity de aluminio primario (770 kt/a: Grundartangi/Islandia, Sebree y Mt. Holly en EE.UU.; 55% de Jamalco) tomador de precio LME + prima regional; ~51% de las ventas a Glencore (30,0% del capital) [10-Q 3T26]. No tiene ventaja de costo propia: lo que captura es una RENTA POLÍTICA (arancel 232 al 50% → MWP de $436/t en 4T24 a $2.411/t promedio 9M26), que si el arancel cae para Canadá va a los importadores y consumidores. La oferta ya respondió (reinicios de Mt. Holly, New Madrid, Golfo, Indonesia) y el mercado paga ~2,5x el EBITDA TTM, igual que a Alcoa (~2,7x), tratándolo como pico; la reinversión (Oklahoma 40% con EGA) depende del mismo arancel.
- Valuación que exige el precio: EV diluido ~$2.629M (105,2M acciones × $27,97 + notas $400M − caja $713M): 2,5x Adj. EBITDA TTM ($1.060,5M), 5,0x el EBITDA FY2027 base ($528M), P/E ajustado TTM 3,5x; −60% desde el máximo de 52s. Para rendir 15%/año a 3 años el precio exige EBITDA FY2029 ~$645M a 5,5x (MWP ~$0,75/lb con LME ~$2.700, el régimen del 50% casi intacto); el precio de hoy coincide con mi base (Canadá con arancel reducido).
- Bull: El arancel del 50% sobrevive para Canadá y el LME se sostiene en ~$3.000 con inventarios mínimos: EBITDA ~$1.040M en 2029, FCF acumulado $2.364M, salida 4,0x → ~$63/acción (+31%/año).
- Bear: Canadá queda exenta/≤10% a mediados de 2027, el MWP vuelve a ~$500/t y el LME a ~$2.450: el EBITDA vuelve al piso histórico (~$60M en 2029) y el mercado lo valúa como en sep-2022 (~0,35x ventas) → ~$10,7/acción (−62%), sin riesgo de solvencia.
- Falsador del analista: Operating income GAAP FY2027 (XBRL OperatingIncomeLoss del 10-K FY2027) menor a $300M (base ~$425M; bear ~$220M; bull ~$850M). (límite 2028-03-15)
- Red flags: dependencia_politica_publica[alta], concentracion_y_gobierno[media], control_interno[media], asignacion_de_capital[media], brecha_informativa[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [4.5–6.5] · mid-cycle ebitda $394M · pérdida permanente si: Si el arancel 232 se desarma para Canadá y el LME vuelve a ~$2.450, el EBITDA vuelve al piso histórico (~$0-100M) y el mercado re-ratea a valle (~0,35x ventas): −62% sin riesgo de solvencia.
- Falsadores secundarios: Canadá obtiene exención o arancel ≤10% sobre el aluminio primario antes del 2027-12-31 (proclamación/acuerdo publicado). (límite 2027-12-31); MWP promedio de un trimestre de 2027 < $0,45/lb Y LME promedio < $2.600/t (compuesto). (límite 2027-12-31)
- Checkpoint 12m: revenue $3,020M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo comercial · tracción 4/4
  · inflexión de valor: Acuerdo EE.UU.-Canadá sobre el arancel al aluminio (1S27) y guía 2027 con el 4T26 (~feb-2027); después, el FID de Oklahoma. (~4m)
  · funded: Autofinanciada: caja $713,0M + $406,9M de líneas sin usar (borrowing base); FCF 9M26 $458,7M; sin vencimientos hasta may-2028. | estrés: Sin gap en el bear: FCF acumulado ~+$110M y caja final ~$770M tras repagar el convertible; una quema de ~$100M/año en valle se cubre >5 años.
  · qué exige el precio (cualitativo): 15%/año exige EBITDA FY2029 ~$645M a 5,5x (MWP ~$0,75/lb con LME $2.700); el precio actual equivale al base (~$394M mid-cycle).
  · test de atraso: Si el bull llega 2 años tarde, el negocio igual gana ~$400-500M/año de EBITDA y acumula caja sin dilución; el costo es de oportunidad y de caja ociosa (sin recompras hasta el FID).
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): ancla 'margin_expand_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 20% = tasa base margin_expand_5y (20%, fila sin verificar) + traslado explicado · base 50% = juicio fundamentado · bear 30% = juicio fundamentado; mid-cycle ebitda $394M SUPERA el récord histórico $250M de la serie — no es normalización sino expansión (revisar)

### TGB  [PASS]  (convicción analista 0.35)
- Negocio/posición: Productor de cobre (ex Taseko, hoy Trekor Metals) con dos activos 100% propios: Gibraltar (BC, open pit de baja ley, ≥19 años de vida, C1 US$2,72/lb en el 3T26) y Florence (Arizona, ISR que produce cátodo, 85 Mlb/año, en ramp-up a nameplate 'early 2027'), más el pipeline Yellowhead (C$2,0B de capex, en evaluación ambiental). Es tomador de precio sin cuello que capture: el diferencial depende casi todo del precio del cobre y, en segundo término, de que Florence llegue a nameplate a C1 ~US$2,0. Comparables del mismo motor: HBM ~4,5-5,9x y ERO ~7,0x EV/EBITDA (agregadores, vigencia no comprobada); el ICSG proyecta superávit refinado de 368 kt en 2027 (respuesta de la oferta). Reinversión: el exceso de caja post-ramp va a repago de deuda; Yellowhead no está financiado.
- Valuación que exige el precio: Precio US$6,07 (−38% desde US$9,82); EV corregido US$2.671M (incluye Cariboo US$68,8M) = 7,7x Adj. EBITDA TTM (C$499,3M ≈ US$347,5M), ~6,0x el EBITDA 2027 de mi base y ~5,5x a cobre spot; P/E ajustado TTM ~19,5x. Para rendir 15%/año a 3 años el precio exige EBITDA atribuible ~US$505-520M en 2029, es decir cobre sostenido ~US$5,05/lb (~spot) con Florence a 85 Mlb y Gibraltar a 125 Mlb.
- Bull: Cobre ≥US$6,00/lb sostenido y Florence a nameplate a C1 ~US$2,0: EBITDA atribuible US$695M en 2029, FCF acumulado ~US$880M, caja neta ~US$436M, salida 6,5x → ~US$13,11/acción (+29%/año).
- Bear: La tesis falla: cobre a US$3,75/lb en 2029 y Florence se queda en ~70% de nameplate con ácido caro; EBITDA US$140M, FCF ~0, y la pared de refinanciación 2029-30 obliga a ~US$100M de equity a ~US$2,00; 7,0x sobre EBITDA de valle → ~US$1,51/acción (−75%).
- Falsador del analista: Revenue FY2027 (XBRL revenue del 40-F FY2027, convertido a USD) menor a US$830M (base ~US$970M; bear ~US$810M; TTM hoy US$803M sin Florence a capacidad). (límite 2028-03-31)
- Red flags: apalancamiento_refinanciacion[alta], dilucion[media], ejecucion[media], inflacion_costos[media], calidad_datos_pack[media], dilucion_activo[baja]
- Underwriting: arquetipo ciclica · métrica obligatoria EV/EBITDA mid-cycle [5.5–6.5] · mid-cycle ebitda $456M · pérdida permanente si: Cobre a ~US$3,75/lb en 2029 con Florence en ~70% de nameplate justo cuando vencen el revolver (oct-2029) y las notas US$500M (may-2030): EBITDA ~US$140M, refinanciación con dilución → −75%.
- Falsadores secundarios: Producción de Florence < 15 Mlb en el 2T27 O C1 de Florence > US$2,50/lb en dos trimestres consecutivos de 2027 (compuesto). (límite 2027-11-15); LME cobre promedio 2027 < US$4,50/lb (~US$9.900/t). (límite 2028-01-31)
- Checkpoint 12m: revenue $970M al 2027-12-31
- INVERTIBILIDAD [satelite] · riesgo escala · tracción 4/4
  · inflexión de valor: Florence a ~7 Mlb/mes (nameplate) en el 1S27 y guía 2027 con el 4T26 (~19-feb-2027). (~6m)
  · funded: Ramp-up pagado: capex de expansión en su tramo final, FCF 9m26 ≈ C$145M antes de coberturas y liquidez disponible C$370,3M (caja + revolver sin usar). | estrés: En el bear el FCF 2027-29 es ~0 y la pared revolver oct-2029/notas may-2030 llega con ~3,1x deuda neta/EBITDA; los covenants del revolver pueden cerrarlo → ~US$100M de equity.
  · qué exige el precio (cualitativo): Rendir 15%/año a 3 años exige EBITDA atribuible ~US$505-520M en 2029 ≈ cobre ~US$5,05/lb sostenido con Florence a 85 Mlb.
  · test de atraso: Si Florence llega a nameplate en 2029 se pierden ~US$150M de FCF (~US$0,40/acción) y la liquidez lo absorbe; el riesgo es que el atraso coincida con un valle de cobre y la pared de refinanciación 2029-30, lo que lleva a dilución.
- ⓘ Observaciones del Verificador (no bloquean — contexto): calibración bull (D3): bull sin ancla empírica (sin_muestra): juicio del analista, no calibrable; respaldo de las probabilidades: bull 20% = juicio fundamentado · base 50% = juicio fundamentado · bear 30% = tasa base mega_proc_minerales (15%, fila sin verificar) + traslado explicado

### CSU.TO  [PASS]  (convicción analista 0.55)
- Negocio/posición: Compra y conserva para siempre >1.600 negocios de software vertical (VMS) en >100 verticales; 77% del revenue 9M26 es mantenimiento/recurrente, con working capital negativo [MD&A 3T26]. La ventaja no es tecnológica sino de asignación de capital: reinvierte >100% del FCFA2S en adquisiciones (retorno reciente estimado ~19% pre-impuestos, cálculo propio) y el orgánico de mantenimiento ajustado por FX nunca fue negativo en 10 años (piso +1% en 2020; 3T26 4%, 5% ex-salud) [MD&A 3T26]. Riesgo de posición: licencias −17% y servicios −5% en 3T26, salud EE.UU. −10%, y el mercado teme que la IA erosione el VMS; management dice que no ve desintermediación 'to any large degree' [call 3T26, nov-2026]. Comparable directo Roper (12,44x EV/EBITDA, 43% bajo su mediana de 10 años [GuruFocus, 22-dic-2026]): el de-rating es de todo el grupo; el crecimiento de CSU (19%, 2% orgánico) es casi todo comprado.
- Valuación que exige el precio: Precio C$2.798,49 = US$1.949 (−21,5% desde el máximo de 52s), market cap $41.310M; EV atribuible $44.384M = 13,6x EBITDA atribuible TTM ($3.270M), 12,9x FY26E; P/FCFA2S TTM 21,2x; P/E TTM 42,9x (amortización de intangibles) y ~30x NTM. Con salida a 14x, rendir el hurdle core de 12%/año a 5 años exige ~10%/año de EBITDA atribuible (vs +23% de EBITA en 2025 y ~18% TTM): el precio descuenta una fuerte desaceleración del compounding. E[V] US$3.947 (C$5.666) → CAGR del valor esperado 15,2%/año; promedio ponderado de CAGR 13,6%; precio de compra al hurdle US$2.239 (C$3.215).
- Bull: El miedo a la IA se disipa o la IA se vuelve producto/pricing del VMS incumbente: orgánico 5% y despliegue al 20% con deals más grandes; re-rating parcial a 17x (sigue bajo la mediana de 10 años de 22,75x).
- Bear: La tesis FALLA: la IA erosiona el mantenimiento del VMS chico y todo el portfolio se comporta como hoy el grupo de salud de EE.UU.; el múltiplo cae al de un software sin crecimiento.
- Falsador del analista: Revenue FY2027 (pack `revenue`) < $14.500M: la reinversión + el orgánico dejaron de componer (límite 2028-03-31)
- Red flags: disrupcion_ia[alta], sucesion[media], pasivo_contingente[media], retornos_reinversion[media], datos_pack[media], discrepancia_documental[baja], brecha_informativa[baja]
- Underwriting: arquetipo compounder · métrica obligatoria incremental_roic [0.11–0.15] · pérdida permanente si: La IA vuelve negativo el orgánico del mantenimiento en todo el portfolio y el múltiplo cae al de un software sin crecimiento (~10x): US$1.747 a 5 años (−10%), cola severa −30%.
- Falsadores secundarios: Orgánico de mantenimiento y recurrente ajustado por FX (consolidado) < 0% en dos trimestres consecutivos antes de 2027-12-31 (hoy 4%; nunca negativo en 10 años) (límite 2027-12-31); FCFA2S por acción FY2027 < $94 (≈ FY26E) Y despliegue de capital > FCFA2S: la reinversión dejó de crear valor por acción (límite 2028-03-31)
- Checkpoint 12m: revenue $15,684M al 2027-12-31
- INVERTIBILIDAD [core] · riesgo escala · tracción 4/4
  · inflexión de valor: Continuidad de la reinversión rentable: orgánico de mantenimiento ≥3% y despliegue de ~$2.400M/año a ~16% pre-impuestos durante 2027, mientras la IA se difunde. (~15m)
  · funded: Autofinanciado: FCFA2S TTM $1.945M; el exceso de despliegue lo cubren caja ($2.693M, ~$1.668M fuera de subsidiarias sin recurso) y la CSI Facility de $1.085M sin usar. Sin emisión de acciones. | estrés: Sin gap: si deja de comprar, el FCFA2S (~$2.000M/año) cubre intereses, leasing, dividendos ($85M) y hasta el put IRGA ($1.295M en 2 años); con EBITDA −15% el FCFA2S sigue ~$1.600M.
  · qué exige el precio (cualitativo): Con salida a 14x, el precio (US$1.949) exige ~10,0%/año de EBITDA atribuible a 5 años para rendir el 12%; CSU hizo +23% de EBITA en 2025 y ~+18% TTM, pero con orgánico total de 1-2%.
  · test de atraso: Si todo sale bien pero 2 años tarde (miedo a la IA persiste y el despliegue rinde 12% dos años más), el base 2031 baja a ~US$3.600 (CAGR ~13%): el negocio sigue generando caja y no necesita capital externo; el costo es crecimiento, no solvencia.
- ⓘ Observaciones del Verificador (no bloquean — contexto): central c2: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c3: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; central c4: fuente NO primaria (media_o_busqueda) — cifra trazable pero NO del cuerpo del filing; tratala como estimación con esa procedencia, no como hecho confirmado por XBRL; calibración bull (D3): ancla 'gr_sales_20_5y' no verificada contra la fuente — informa, no gatea; respaldo de las probabilidades: bull 22% = tasa base gr_sales_20_5y (12%, fila sin verificar) + traslado explicado · base 55% = juicio fundamentado · bear 23% = juicio fundamentado; ajuste de balance 'Holdbacks de adquisiciones (pagos diferidos por negocios ya comprados)' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda; ajuste de balance 'Contingent consideration (earn-outs) a valor razonable, no incluida en' aplicado (es conservador) pero sin respaldo pleno: fuente media_o_busqueda; ajuste de balance 'RECLASIFICACIÓN (no es caja): participación atribuible (60,65%) en Ass' (caja adicional) NO aplicado: fuente media_o_busqueda; ajuste de balance 'RECLASIFICACIÓN (no es caja): participación de 12,7% en Sabre a valor ' (caja adicional) NO aplicado: fuente media_o_busqueda

=== FLAGS DE SUPERVIVENCIA (respondé a cada uno) ===
- AVAV:material_weakness
- AVAV:restatement
- TE:material_weakness
- SMCI:material_weakness
- TMDX:material_weakness
- SHMD:material_weakness
- CENX:material_weakness
- CENX:restatement



Para los nombres de decisión material, leé su análisis completo con leer_memo(ticker) antes de dimensionar. Después usá validar_ips para chequear tu propuesta y llamá a emitir_decision.