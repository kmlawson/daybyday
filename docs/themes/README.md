# Browse by Theme

Edit the UTF-8 CSV for a subject to change its membership. Copy the first two columns of [the publication catalog](../../csv/publications.csv) as publication_id and title. In the build workspace the catalog lives in github/csv/publications.csv. Keep the header and quote titles containing commas. A title may appear in several themes.

[groups.json](groups.json) sets the order of the four headings and the names and files of their themes. Run `python3 build.py` in the build workspace to validate IDs, titles and duplicate rows and embed the lists in the site. The browser needs no CSV files.

The original twenty new themes were retained even where the catalog has fewer than six titles. For the second round, the cutoff was six distinct catalog entries before filtering. Three suggestions fell below that cutoff.

- Gandhi & His Press had Indian Opinion, Young India and Harijan.
- Black American Press had The Washington Bee, The Crisis and Negro Digest.
- Libraries & Librarianship had Indian Librarian, New Zealand Libraries, South African Libraries, Quarterly Bulletin of the South African Library and The Australian Library Journal.

The counts below reflect the initial curation. The website recalculates counts for the active filters. Enable **Include publications beyond East Asia** to see all subjects.

## Society & Politics

- [Women's Periodicals](women.csv) (103) — Australian Home Journal, Better Homes and Gardens, Burda Moden
- [Leading East Asia English Newspapers](east-asia-english-newspapers.csv) (20) — English-language dailies and weeklies including Japan Times, Japan Advertiser, Japan Weekly Mail, Japan Chronicle, Japan Chronicle Weekly and North China Herald.
- [Treaty Port & Expatriate Press](treaty-ports.csv) (29) — China Mail, China Weekly Review, Hong Kong Daily Press
- [Jewish & Émigré Press](jewish-emigre.csv) (8) — Acht Uhr Abendblatt, Gelbe Post, Mitteilungen der Vereinigung der Emigranten-Ärzte in Shanghai
- [Religion & Missionaries](religion.csv) (27) — 佛學半月刊, 佛學月刊, 佛教日報
- [Socialism, Communism & Labour](labour.csv) (91) — 人民日報, 労働婦人, 工人之路
- [Military & War](war.csv) (20) — 山東榮軍, 抗戰日報, 救亡日報
- [International Affairs & Intelligence](international.csv) (63) — Beijing Review, China Monthly Review, China Weekly Review
- [Government Gazettes & Official Publications](official.csv) (15) — 上海市政府公報, 國民政府公報, Boletín Oficial de la provincia de Logroño
- [Late Qing Reform & Revolution](qing.csv) (7) — 國聞報, 新民叢報, 民報
- [New Culture & Intellectual Debate](new-culture.csv) (8) — 國聞周報, 學衡, 少年中國
- [Japanese-Language Press Beyond Japan](japanese-abroad.csv) (7) — 京城日報, 北支, 台湾時報
- [Resistance to Japan](resistance.csv) (7) — 抗戰日報, 救亡日報, 文匯報
- [Cold War Asia for English Readers](cold-war.csv) (14) — Beijing Review, China Pictorial, Chinese Literature
- [Anarchism & Libertarian Movements](anarchism.csv) (29) — Liberty: A Journal of Anarchist Communism, Mujeres Libres, Freedom
- [Women’s Suffrage](suffrage.csv) (11) — 婦人運動, 婦選, The Common Cause of Humanity
- [Immigrant Press in the United States](immigrant-us.csv) (12) — Abendpost und Sonntagpost, De Sheboygan Nieuwsbode, Der Lecha Caunty patriot

## Arts, Literature & Popular Culture

- [Illustrated Press & Photography](illustrated.csv) (34) — China Pictorial, 上海漫畫, 上海畫報
- [Film & Popular Entertainment](cinema.csv) (23) — 上海影壇, 上海書壇, 影戲生活
- [Satire, Cartoons & Comics](satire.csv) (8) — 上海漫畫, 半角漫畫, 笑報
- [Science Fiction & Fantasy](science-fiction.csv) (4) — Astounding Stories, Weird Tales, Galaxy Science Fiction
- [Literature & Literary Culture](literature.csv) (42) — Chinese Literature, 三千里文學, 女人藝術
- [Music, Radio & Broadcasting](music.csv) (15) — 廣播週報, 電聲日報, 조선음악
- [Architecture, Design & Interiors](architecture.csv) (27) — 건축과 건설, Building, The Builder
- [Shanghai’s Little Newspapers (Xiaobao)](xiaobao.csv) (7) — 上海小報, 世界小報, 晶報
- [Language, Script Reform & Translation](language.csv) (8) — Chinese Literature, 말과 글, 번역월간
- [Fashion & Dressmaking](fashion.csv) (8) — スタイル, Burda Moden, McCall’s
- [Books, Publishing & Reviews](publishing.csv) (11) — 근간도서, 신간도서, Kirkus Reviews (Virginia Kirkus Service)

## Science, Health & Technology

- [Academic Journals](academic.csv) (52) — Archiv für Frauenkunde und Eugenik, Australian Outlook, Current Science
- [Science, Technology & Invention](science.csv) (18) — 대중과학, 체신, Audio Magazine
- [Medicine, Health & Hygiene](health.csv) (14) — 婦人衞生雜誌, 家庭衛生, 衛生報
- [Geography & Earth Sciences](geography.csv) (6) — 地學雜誌, 禹貢, National Geographic
- [Manufacturing & Industrial Development](manufacturing.csv) (12) — 식료공업, 中国纺织, Automotive Daily News

## Commerce, Travel & Everyday Life

- [Business, Commerce & Economics](business.csv) (24) — Far Eastern Review, 경제건설, 경제지식
- [Travel & Exploration](travel.csv) (4) — 旅行雜誌, National Geographic, Travel
- [Agriculture & Rural Life](agriculture.csv) (9) — 農民, 農民生活, Farmers' home journal
- [Education, Students & Youth](education.csv) (27) — 中國青年, 保育, 兒童日報
- [Evening & Night Newspapers](evening.csv) (35) — 北平晚報, 南京晚報, 南京晚報
- [Rail, Road & Shipping](transport.csv) (14) — 교통운수, Marine Review and Marine Record, Automotive Daily News
- [Banking, Markets & Economic Statistics](markets.csv) (7) — SEC Monthly Statistical Review, SEC Statistical Bulletin, The Economist

