# Loppuraportti


## 1. sprintti

Ensimmäisen sprintin alussa ryhmä loi Discord-kanavan, joka toimi pääasiallisena kommunikaatiovälineenä projektin aikana. Ryhmä sopi ajat yhteisille tapaamisille ja asiakastapaamiselle sekä laati pelisäännöt. Ensimmäisessä tapaamisessa laadittiin myös user storyja ensimmäistä sprinttiä varten ja rekisteröitiin repositorio palautussovellukseen. Repositorio ja backlogit saatiin helposti luotua annetun boilerplaten avulla. Boilerplate toimi hyvänä alustana projektille, sisälsi paljon arvokkaita ohjeita ja sen muokkaaminen ryhmän tarpeisiin oli helppoa. Kaikille ryhmäläisille annettiin oikeudet repositorioon ja myöhemmin myös Github-projektiin, joka toimi projektin backlogina. Oikeudet repositorioon eivät automaattisesti antaneet oikeuksia Github-projektiin, mitä voisi tarkentaa ohjeissa. Kellään ryhmäläisellä ei ollut aikaisempaa kokemusta Github-projekteissa työskentelystä, mikä hidasti alkuun pääsemistä koska opeteltavaa oli paljon.

OKD-klusterin kanssa oli ongelmia heti alussa, koska ryhmän projektia ei näkynyt klusterilla. Tästä syystä projektin vieminen klusterille myöhästyi hieman ja tiimi ei ehtinyt juuri opettelemaan klusterin käyttöä. Siksi solvellusta ei esitelty klusterilta ensimmäisessä asiakastapaamisessa. Joillakin ryhmäläisillä oli alussa käytössä väärä Pythonin versio, mistä aiheutui ongelmia kun sovellusta yritettiin käynnistää. Muilta osin ryhmä ei kohdannut teknisiin asioihin liittyviä ongelmia ensimmäisessä sprintissä. Sprintin lopuksi ryhmä piti retrospektiivin, jossa mietittiin parannuskohteita. Lisäksi ryhmä valitsi työlle lisenssin.


## 2. sprintti

Olisi voinut luulla että rajun alun jälkeen asiat muuttuisivat heti paremmaksi, mutta kuten vanha kansa sanoo "ongelma seuraa toista". Toisen sprintin alkua vaivasivat työnjako, githubin backlog-toiminnallisuuden käytön ongelmat ja ristiin menevät muokkaukset. Hetken aikaa tuntui siltä että lupaavasti alkanut huipputiimimme täynnä itseohjautuvia tiimipelaajia kaatuisi triviaaleihin seikkoihin. 
Scrum Master astui kuitenkin kehiin ja kehitimme uudet, paremmat pelisäännöt työnjaon ja muokkauksien suhteen. Tässä vaiheessa kävi selväksi, että olimme muun muuassa astuneet "ennenaikainen optimisointi" -ansaan, jossa uutta juuri lisättyä koodia ruvettiin muuttelemaan ja yhdistämään pohjakoodiin tavalla, joka sekoitti sen alkuperäisen kehittäjän pelikirjan ja jatkomuutokset, muutosten ainoana tuloksena ollen hieman vähemmän koodia toiminnan pysyessä samana. Yhteisistä käytänteistä sopimisen jälkeen ryhmähenkemme nousi taivaisiin (lol) ja tehtävien suhteen alkoi muodostua orgaanista, itseohjattua erikoistumista. Jokaisen muokkaajan ei esimerkiksi tarvinnut enää huolehtia OKD-asioista ja reposition omistaja otti vastuun repositioon ja sen actioneihin liittyvistä säädöistä. Githubin backlog-toiminnallisuus saatiin kuntoon ja tavat lisätä taskeja, subtaskeja ja "assigneet" jokaiselle tehtävälle tulivat myös selväksi.
Kaikki sprinttiin otetut toiminnallisuudet saatiin valmiiksi hyvässä ajassa. "Viime tingassa on ok" ajattelumalli alkoi kuitenkin nostaa rumaa päätään. 

Varsinaisena ongelmana nousi esiin branchien käyttämättömyys ja jatkuva virta pikkucommiteja, joista osa vielä rikkoi testit ja vaati korjauscommitin. Lisäsimme uuden toiminnallisuuden lisäämisen branchehin ennen mergerämistä sprint taskeihin. Samoin tehtiin robustimmalle CI-käytännölle. Uudet toimintasäännöt ja työnjako vietiin kolmossprinttiin. Ryntäsimme optimistisena tuulispäänä kohti kolmossprinttiä.

## 3. sprintti

Kolmas sprintti vaikuitti ensimmäisletä sprintiltä, jossa ryhmän työskentely rupesi sujumaan sulavasti. Tiesimme jo asiakastapaamisen jälkeen, miten lähdetään toimimaan seruaavan viikon ajan. Projektin edistämisestä rupesi muodostumaan omanlainen rutiini, joka koostui viikottaisista tapaamisista, jotka olivat kolmanteen sprinttiin menneessä löytäneet oman tasapainonsa, sekä yhteisymmärryksestä siitä, miten me oikein tätä projektia edistetään.

Kolmannessa sprintissä sovellukseen lisäättiin yksi tärkeimmistä toiminnallisuuksista. BibTeX tiedoston muodostaminen lähteineen ja useampi pienenmuotoinen korjaus ja muutos rupesi selventämään sovelluksen toimintalogiikkaa. Vaikka lisättävää oli vielä ja pieniä korjauksia saatiin thedä ihan loppupalautukseen asti oli sovelluksessa kaikki vaadittava toiminnallisuus ainakin alkeellisessa muodossa toteutettu tässä vaiheessa. Tässä sprintissä saatiinkin aikaan enemmän kuin mitä oltiin alkuperäisesti suunniteltu. Tämäkin puhuu sen puolesta, että vasta kolmannen sprintin aikana rupesivat astiat sujumaan.

Kolmannen sprintin aikana kohtasimme vielä kuitenkin merkittäviä haasteita. Backolign hallinnointi ja ylläpito tuntui olevan hankalaa koko miniprojektin ajan ja näin myös kolmannessa sprintissä. Vaikka tämä käytäntö rupesi sujumaan paremmin jouduimme silti vielä siistimään backlogeja ennen asiakastapaamista ryhmämme kesken. Meille jäin epäselväksi, miten backlogin ylläpitäminen voi olla näin vaikeaa. Tämä ei merkittävästi haitannut työntekoa, opimme kommunikoimaan aktiivisemmin discotdin välityksellä, lähinnä backlogi jäi aina tarkitsettavaksi ja päivitettäväksi sprintin lopuksi. Tässäv aiheessa meillä olikuitenkin selvä suunta ja näkemys siitä, miten projekti saatetaan päätökseen.

## 4. sprintti

Neljännen sprintin alkuun mennessä projektin tekemisestä oli jo tullut melko sujuvaa. Työnjako oli kaikille selkeä ja jokainen sai oman osuutensa ajoissa valmiiksi. Backlogia ylläpidettiin aktiivisemmin kuin aiemmissa sprinteissä, mikä olikin yksi neljännelle sprintille sovituista parannuskohteista. Jo projektin alkuvaiheessa oli sovittu, että muutokset tehdään omiin haaroihin ja mergetään main-haaraan vasta, kun muutokselle on tehty testit, jotka menevät läpi. Ryhmällä oli aluksi vaikeuksia tämän noudattamisessa, mutta neljänteen sprinttiin mennessä tästäkin oli tullut kaikille luontevaa. Myös commitien koon ja sisällön järkevänä pitämisessä oli ollut vaikeuksia, mutta otimme tämän parannuskohteeksi neljännelle sprintille ja onnistuimme parantamaan commitien laatua.

Loppudemo sujui hyvin. Ehdimme esitellä kaikki sovelluksen tärkeimmät toiminnot, ja sovellus toimi niin kuin pitikin. Neljännen sprintin aikana oli lisätty tägitoiminto, joka oli testattu toimivaksi. Otimme kuitenkin pienen riskin mergetessämme sen main-haaraan juuri ennen loppudemoa. Riskin ottaminen kannatti, sillä tägitoiminto toi sovellukseen paljon lisäarvoa. Kolmas parannuskohteemme oli juuri se, ettei isoja muutoksia tehtäisi alle kolme tuntia ennen palautusta. Emme siis täysin onnistuneet tämän noudattamisessa, mutta ainakin tehdyt muutokset oli tällä kertaa testattu toimiviksi ennen niiden lisäämistä. Neljännen sprintin päätteeksi totesimme, että projekti oli sujunut kokonaisuudessaan hyvin ja että vaikeuksista huolimatta olimme saaneet sovelluksen valmiiksi ja toimintakelpoiseksi.





## Mikä sujui projektissa hyvin

- Loppudemo
- Asiakastapaamiset
- Jatkuva integraatio
- Työnjako
- Psykologinen turvallisuus



## Mitä pitäisi parantaa seuraavaa kertaa varten

- Varmistaa, että ryhmien projektit näkyvät klusterilla
- Enemmän keskustelua, olisi mukava käydä bissellä jonkun kanssa työn ulkopuolella, ainakin tällä lisenssillä
- Enemmän kommentointia koodiin
- tekoälyn käyttöön liittyvää keskustelua


## Mitä asioita opittiin

- Github-projektien käyttäminen
- Jatkuva integraatio
- Lisää Robot-testeistä
- Miten scrum toimii käytännössä



## Mitä asioita oltaisiin haluttu oppia

- Uusia toteutusteknologioita - Flask oli jo ennestään tuttu
- Kaupallisen ohjelmoinnin toimintamalleista



## Mikä tuntui turhalta

- Loppuraportin kirjoittaminen
- Samojen asioiden tarpeeton toisto toimintamalleissa
- kurssin työmäärä

### Projektiin osallistujat:

- Hugo Åkerlund
- Georgi Varavko
- Valtteri Konkola
- Linnea Tiilikka
- Ricco Kaints
