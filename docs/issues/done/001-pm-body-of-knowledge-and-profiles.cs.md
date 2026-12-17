# Issue #1: Znalostní báze projektového řízení a skládané profily v spec-kit-pm

**Status**: Implemented
**Type**: Enhancement
**Priority**: high
**Created**: 2026-12-17
**Closed**: 2026-12-17
**GitHub**: #1
**Language**: český překlad; originálem je [001-pm-body-of-knowledge-and-profiles.md](001-pm-body-of-knowledge-and-profiles.md), který má přednost

## Shrnutí

Rozšířit kit `submodule/spec-kit-pm` o **znalostní bázi** (`body-of-knowledge/`): katalog standardů,
metodik, frameworků, přístupů, technik a nástrojů projektového řízení. Každá položka je samostatný
modul se strojově čitelným popisem (`manifest.json`) a instrukcemi pro AI agenty i lidi (Markdown).
Projekt pak řídí **profil**, který z modulů skládá vlastní kombinaci (kompozice místo dědičnosti),
aniž by se jejich obsah duplikoval.

Kit nesmí být sbírkou převzatých textů: u licencovaného obsahu (PRINCE2, ISO, PMBOK, SAFe…)
obsahuje jen vlastní stručný popis, odkaz na zdroj a návod, jak ho legálně získat.

## Kontext

### Výchozí stav kitu

Kit existoval před tímto issue. Obsahuje šablony (`templates/`), principy (`principles/`, např.
Copy & Adapt), agenty (`agents/`), workflow (`workflows/`), datové kontrakty (`contracts/`, JSON
Schema), referenční skripty (`scripts/python/`), CLI `specpm` (`src/specify_cli/`) a testy (`tests/`).
Pravidla kitu jsou v `submodule/spec-kit-pm/CLAUDE.md` a platí i pro tuto práci (vše trvalé anglicky,
`.cs.md` jen jako překlad, camelCase klíče v JSON, kontrakt ke každému strojově čitelnému souboru,
testy přes `uv run pytest`).

Adresář `profiles/` dnes slouží k **firemnímu přizpůsobení** (`profiles/example-company/identity.yml`,
sekce *Profiles (Company Customization)* v `README.md`), ne ke skládání metodik.

### Ruční podklady (necommitnuté, v submodulu)

Autor issue připravil ručně tyto soubory jako **inspiraci**, nejsou to hotová řešení:

| Soubor | Stav |
| ------ | ---- |
| `body-of-knowledge/techniques/risk-management/pre-mortem/manifest.json` | Vyplněný manifest modulu (`id`, `name`, `type`, `category`, `version`, `description`, `applicablePhases`, `compatibleWith`) |
| `body-of-knowledge/techniques/risk-management/pre-mortem/instructions.md` | Prázdný |
| `body-of-knowledge/techniques/risk-management/pre-mortem/README.cs.md` | Jedna věta: manifest umožňuje AI agentům moduly automaticky vyhledávat a používat |
| `body-of-knowledge/techniques/risk-management/pre-mortem/{examples,schemas,templates}/` | Prázdné adresáře, navržená struktura modulu |
| `profiles/ai-innovation/manifest.json` | Vyplněný profil: seznamy `standards`, `methodologies`, `frameworks`, `approaches`, `techniques` podle `id` modulů |
| `profiles/ai-innovation/{README.md,lifecycle.json,gates.json,governance.json,roles.json}` | Prázdné, navržená struktura profilu |
| `profiles/README.cs.md` | Jedna věta: profily jsou nejdůležitější část, skládají kombinace bez duplikace |

Věcné podklady (kategorie a seznamy položek) jsou v sekci [Podklady](#podklady) na konci souboru.

## Problém

- Kit říká, *jak* plánovat a kontrolovat projekt, ale nemá strukturovaný přehled metod, ze kterých
  si projekt vybírá, ani způsob, jak výběr zapsat strojově čitelně.
- Projekt nemá být svázán s jednou metodikou (jen PRINCE2, jen Scrum). Potřebuje kombinaci podle
  svého charakteru, např. AI projekt: ISO 21502 + PRINCE2 + CRISP-DM + Stage-Gate + Scrum + Lean
  Startup + techniky RACI, Pre-mortem, WBS, MoSCoW.
- Část zdrojů je placená nebo licencovaná; kopírování jejich obsahu do kitu by porušilo licence.

## Požadavky

### 1. Licence a zdroje

1. Kit je nástroj, ne kolekce stažených informací.
2. Modul licencovaného zdroje obsahuje jen vlastní stručný popis (vlastními slovy), odkaz na
   vlastníka, typ licence a postup, jak zdroj legálně získat (koupit, stáhnout, kde je volně).
3. Manifest to nese ve strojově čitelné podobě (např. `source`, `license`, `access`); přesná pole
   navrhne implementace.
4. Žádné převzaté texty, tabulky ani diagramy z licencovaných zdrojů.

### 2. Kategorie

Šest kategorií podle tabulky [Základní rozdíly](#základní-rozdíly): standard, metodika, framework,
přístup, technika, nástroj. Hodnota `type` v manifestu je jedna z nich. Kategorie „nástroj“ zatím
nemá položky; struktura s ní musí počítat.

### 3. Modul znalostní báze

1. Jeden modul = jeden adresář `body-of-knowledge/<kategorie>/…/<id>/`. Zda zůstane mezivrstva
   skupiny (`techniques/risk-management/`) jako v ručním podkladu, rozhodne a zdokumentuje implementace.
2. Povinně `manifest.json` a `instructions.md` (instrukce pro AI agenta i člověka: kdy modul použít,
   vstupy, postup, výstupy, kontroly). Volitelně `templates/`, `schemas/`, `examples/`.
3. Každý modul má vlastní verzi (semver), verzuje se nezávisle na kitu.
4. Manifest umožní agentovi modul najít a rozhodnout o použití: fáze (`applicablePhases`),
   slučitelnost (`compatibleWith`), skupiny podle přístupu (viz bod 5).
5. Druhý pohled z podkladů ([Přehled podle přístupu k řízení](#přehled-podle-přístupu-k-řízení):
   agilní, inovační a experimentální, další skupiny přibudou) se zapíše jako vlastnost modulu
   (např. pole skupin), ne jako druhá kopie obsahu. Přehledové tabulky se z manifestů generují
   nebo testem ověřují.
6. Ruční podklad `pre-mortem` se dokončí jako první, vzorový modul.

### 4. Profily

1. Profil skládá moduly podle `id` (jako `profiles/ai-innovation/manifest.json`), obsah modulů
   nekopíruje.
2. Profil může doplnit vlastní životní cyklus, brány, governance a role (`lifecycle.json`,
   `gates.json`, `governance.json`, `roles.json`). Implementace rozhodne, které z nich jsou
   v první verzi potřeba; prázdný soubor bez kontraktu nevznikne.
3. Odkaz na neexistující modul je chyba, kterou zachytí test.
4. `ai-innovation` se dokončí jako vzorový profil.
5. Navázání na projekt: Charter (`templates/project/charter.md`) může uvést profil projektu.
   Implementace navrhne, zda a jak.

### 5. Kontrakty, CLI a dokumentace

1. JSON Schema pro manifest modulu a manifest profilu v `contracts/`, v souladu s
   `contracts/README.md`.
2. Nový adresář `body-of-knowledge` v `KIT_ITEMS` (`src/specify_cli/_assets.py`) a v
   `force-include` (`pyproject.toml`).
3. Aktualizace `README.md` (+ `README.cs.md`) a struktury v `CLAUDE.md` kitu.
4. Vztah k existujícím částem popsaný a bez duplicit:
   - **principy**: Copy & Adapt je v podkladech i jako přístup; modul přístupu odkáže na princip,
     neopakuje ho,
   - **agenti**: `agents/pm.md` a `agents/risk-analyst.md` umí moduly profilu najít a použít
     (např. risk-analyst použije Pre-mortem),
   - **šablony**: výstup modulu navazuje na existující šablony (Pre-mortem → registr rizik).
5. České soubory z ručních podkladů (`README.cs.md`, `profiles/README.cs.md`) dostanou anglický
   originál; česká verze zůstane jen jako překlad podle pravidel kitu.

### 6. Rozsah katalogu v tomto issue

1. Manifest (bez `instructions.md`) pro každou položku z podkladů, aby katalog byl úplný a agent
   ho mohl prohledávat.
2. Plné `instructions.md` pro Pre-mortem a pro moduly, které používá profil `ai-innovation`.
   U licencovaných položek (ISO 21502, PRINCE2) jen popis, zdroj a postup získání.

## Otevřené otázky (rozhodnout s autorem před implementací)

1. **Dva významy `profiles/`**: sdílet adresář pro firemní přizpůsobení i skládání metodik (např.
   pole `kind` v manifestu), nebo skládané profily oddělit do jiného adresáře? Implementace navrhne
   variantu a počká na schválení.
2. Mezivrstva skupin v cestě modulu (`techniques/risk-management/pre-mortem` vs.
   `techniques/pre-mortem`).
3. Které soubory profilu (`lifecycle`, `gates`, `governance`, `roles`) patří do první verze.

## Rozhodnutí

Autor nechal otevřené otázky na implementaci (2026-12-17). Rozhodnuto takto:

1. **Skládané profily jdou do nového adresáře nejvyšší úrovně `project-profiles/<id>/`.**
   `profiles/` vznikl s prvním návrhem kitu (spec 003) jako profil **organizace**, která si kit
   forkuje: `profiles/<org>/identity.yml`, principy organizace v `profiles/<org>/principles/`,
   další otázky iniciace. `agents/pm.md` vybírá z `profiles/` nejvýš jeden profil podle organizace
   a profily nikdy neslučuje. Skládaný profil projektu je jiná věc (volí se pro projekt a skládá
   moduly), sdílený adresář by toto pravidlo porušil. `profiles/` zůstává organizacím a popisuje
   se jako „profil organizace“; nový pojem je „profil projektu“.
2. **Plochá cesta modulu `body-of-knowledge/<typ>/<id>/`** (např. `techniques/pre-mortem/`), kde
   `<typ>` je množné číslo hodnoty `type` z manifestu. Skupina z podkladu (`risk-management`) je
   pole `category` v manifestu, takže modul se najde jedním pravidlem a test ověří, že cesta
   odpovídá `type` a `id`. Každé `id` je jedinečné v celém katalogu.
3. **První verze profilu projektu: `manifest.json`, `README.md` a `lifecycle.json`.**
   `lifecycle.json` obsahuje fáze profilu a rozhodovací brány mezi nimi (jeden kontrakt, protože
   brána existuje jen mezi dvěma fázemi). `governance.json` a `roles.json` vynechány: role projektu
   jmenuje Charter a jejich přiřazení je výstupem techniky RACI. Lze je přidat později s vlastním
   kontraktem.
4. **Další rozhodnutí implementace:**
   - Pole manifestu `status` je `catalogued` (jen manifest) nebo `documented` (s
     `instructions.md`); `instructions.md` je povinný jen u modulů `documented`.
   - Položky jmenované jen v přehledu podle přístupu dostanou kategorii: Scrumban -> approach,
     Crystal -> methodology. PMBOK Guide, zmíněný v poznámce ke standardům, je modul typu standard.
   - Charter jmenuje profil ve volitelném poli front matter `project_profile`.

## Závěrečná poznámka

- Implementováno v `main` spec-kit-pm 7f49950 (commity c473fa6 a 7f49950 nad podklady b1e885e);
  spec-kit-pm-dev na něj ukazuje submodulem.
- Převzetí: [acceptance-001.md](../../testing/acceptance-001.md), kolo 1 CONDITIONAL, kolo 2 PASS.
- Odchylka od [Postupu](#postup): podle rozhodnutí autora byla větev do `main` spec-kit-pm
  zmergována přímo, ne přes pull request.
- Mezery nalezené mimo toto issue: #2, #3, #4, #5, #6.
- Zbývá: issue pro `portunix specpm` (Mimo rozsah) zatím není založeno; vzdálená větev
  `feature/001-pm-body-of-knowledge` spec-kit-pm nebyla smazána.

## Mimo rozsah

- Implementace v `portunix specpm` (Go, repozitář Portunix). Kit je kanonický zdroj; na
  Portunix vznikne samostatné issue, až bude struktura schválená.
- Převzetí obsahu licencovaných zdrojů.

## Postup

1. Práce probíhá v submodulu `submodule/spec-kit-pm` na vlastní větvi repozitáře spec-kit-pm a
   končí pull requestem do spec-kit-pm.
2. Ruční podklady jsou výchozí bod: upravit, doplnit nebo nahradit, ne zahodit bez náhrady.
3. Po merge v spec-kit-pm se v spec-kit-pm-dev commitne nový ukazatel submodulu.

## Kritéria přijetí

1. Existuje `body-of-knowledge/` s manifestem pro každou položku z podkladů a s plným vzorovým
   modulem Pre-mortem.
2. Existuje vzorový profil `ai-innovation` skládající moduly podle `id`, bez kopírování obsahu.
3. Manifesty modulů a profilů mají JSON Schema v `contracts/` a testy je validují.
4. Test odhalí profil odkazující na neexistující modul.
5. Žádný modul neobsahuje převzatý text licencovaného zdroje; licencované moduly uvádějí zdroj,
   licenci a postup získání.
6. `uv run specpm init` nainstaluje i `body-of-knowledge/` (test v `tests/test_cli.py`).
7. `README.md`, `CLAUDE.md` kitu a `README.cs.md` popisují znalostní bázi a profily; markdownlint
   prochází.
8. Otevřené otázky jsou rozhodnuté a rozhodnutí zapsané v tomto souboru.

## Testování

- `uv run pytest` v `submodule/spec-kit-pm` (validace manifestů proti schématům, rozlišení
  odkazů profilů, instalace CLI)
- `markdownlint-cli2` nad změněnými Markdown soubory
- Ruční zkouška: agent PM v pokusném projektu s profilem `ai-innovation` najde a použije Pre-mortem
- Akceptační protokol `docs/testing/acceptance-001.md` podle
  [TESTING_METHODOLOGY.md](../../contributing/TESTING_METHODOLOGY.md)

## Podklady

### Moje návrhy

Spec kit by neměl být kolekcí stažených informací, protože některé informace jsou pod zpoplatněnou
licencí. Měl by být nástrojem, který obsahuje základní informace, jak se rozhodnout, jak řídit
projekt a jak si příslušné zdroje zajistit, případně stáhnout, a to bez porušení licencí.

### Návrh architektury od ChatGPT

Hlavní myšlenkou je kompozice namísto dědičnosti. Projekt nemusí být řízen výhradně podle PRINCE2
nebo Scrumu. Jeho profil určuje, které komponenty používá.

Tuto architekturu navrhuji jako vlastní modulární systém, nikoliv jako existující standard.
Záměrně používám JSON pro strojově čitelné definice a Markdown pro instrukce AI agentům i lidem.
Jednotlivé moduly bych navíc verzoval nezávisle, aby bylo možné postupně rozšiřovat znalostní
základnu bez změny celého frameworku.

### Základní rozdíly

| Kategorie | Na jakou otázku odpovídá |
| --------- | ------------------------ |
| Standard | Jaké požadavky a principy bychom měli respektovat? |
| Metodika (Methodology) | Jak konkrétně máme projekt řídit? |
| Rámec (Framework) | Jakou strukturu máme použít a přizpůsobit? |
| Přístup (Approach) | Jakým způsobem máme k projektu přistupovat? |
| Technika (Technique) | Jak máme provést konkrétní činnost? |
| Nástroj (Tool) | Čím máme danou činnost realizovat? |

### Standardy projektového řízení

Standardy definují obecně uznávané principy, doporučení nebo požadavky. Nemusí určovat konkrétní
postup realizace projektu.

| Standard | Zaměření |
| -------- | -------- |
| ISO 21500 | Kontext a koncepty projektového řízení |
| ISO 21502 | Doporučení pro řízení projektů |
| ISO 21503 | Řízení programů |
| ISO 21504 | Řízení portfolia |
| ISO 21505 | Governance projektů, programů a portfolií |
| PMI – The Standard for Project Management | Principy projektového řízení |
| IPMA ICB4 | Standard kompetencí projektových manažerů |

### Metodiky a ucelené metody

Metodika zpravidla definuje procesy, role, odpovědnosti, dokumentaci a způsob rozhodování.

| Metodika / metoda | Zaměření |
| ----------------- | -------- |
| PRINCE2 | Komplexní řízení projektů |
| PRINCE2 Agile | Projektové řízení s agilní realizací |
| DSDM | Agilní projektové řízení |
| Extreme Programming (XP) | Softwarový vývoj |
| Feature-Driven Development | Vývoj řízený funkcionalitami |
| CRISP-DM | Datové a ML projekty |
| TDSP | Realizace datových projektů |
| Six Sigma / DMAIC | Zlepšování procesů |

### Frameworky

Framework poskytuje základní strukturu, pravidla a omezení, ale ponechává prostor pro vlastní
implementaci.

| Framework | Zaměření |
| --------- | -------- |
| Scrum | Iterativní realizace komplexních produktů |
| SAFe | Agilní řízení velkých organizací |
| LeSS | Škálování Scrumu |
| Nexus | Koordinace Scrum týmů |
| Scrum@Scale | Propojení agilních týmů |
| Disciplined Agile | Výběr vhodného způsobu práce |
| Stage-Gate | Etapy a rozhodovací brány |
| Cynefin | Rozhodování podle charakteru problému |
| OKR | Řízení cílů a výsledků |
| MSP | Řízení programů |
| MoP | Řízení portfolia |

### Přístupy, filozofie a procesní modely

Určují základní způsob uvažování a organizace práce.

| Přístup | Princip |
| ------- | ------- |
| Waterfall | Sekvenční realizace |
| Agile | Adaptivní realizace |
| Lean | Maximalizace hodnoty, omezení plýtvání |
| Hybrid | Kombinace různých přístupů |
| Lean Startup | Experimentální ověřování hypotéz |
| Design Thinking | Orientace na potřeby uživatele |
| Kanban | Optimalizace toku práce |
| Copy & Adapt | Převzetí a přizpůsobení řešení |
| Effectuation | Využití dostupných prostředků |
| Discovery-Driven Planning | Ověřování předpokladů |

### Techniky projektového řízení

Techniky řeší konkrétní dílčí úlohy a lze je používat napříč metodikami.

| Technika | Účel |
| -------- | ---- |
| WBS | Rozklad projektu |
| RACI | Rozdělení odpovědností |
| CPM | Analýza kritické cesty |
| CCPM | Řízení kritického řetězce a rezerv |
| PERT | Odhad časové náročnosti |
| EVM | Měření výkonnosti projektu |
| SWOT | Strategická analýza |
| Pre-mortem | Identifikace rizik |
| MoSCoW | Prioritizace |
| PDCA | Průběžné zlepšování |
| Monte Carlo | Pravděpodobnostní analýza rizik |
| Delphi | Expertní odhad |
| Planning Poker | Odhad pracnosti |
| Rapid Prototyping | Rychlé ověřování řešení |

### Přehled podle přístupu k řízení

Druhý pohled na stejné metody: místo kategorie (standard, metodika, framework) je třídí podle
přístupu k řízení projektu.

#### Agilní (adaptivní) řízení projektů

Vhodné tam, kde na začátku neznáme přesnou podobu výsledného řešení a potřebujeme reagovat na nové
poznatky.

| Metoda / rámec | Princip |
| -------------- | ------- |
| Scrum | Krátké vývojové cykly, sprinty |
| Kanban | Plynulé řízení toku práce a omezení rozpracovanosti |
| Extreme Programming (XP) | Důraz na kvalitu softwarového vývoje |
| Lean | Minimalizace plýtvání a maximalizace hodnoty |
| Scrumban | Kombinace Scrumu a Kanbanu |
| Crystal | Přizpůsobení způsobu práce velikosti a charakteru týmu |
| DSDM | Iterativní dodávání při pevném čase a rozpočtu |
| Feature-Driven Development | Vývoj řízený jednotlivými funkcionalitami |

#### Inovační a experimentální přístupy

Tyto přístupy jsou zajímavé především pro AI projekty, výzkum a vývoj nových produktů. Ne všechny
jsou samostatnými metodikami projektového řízení.

| Metoda / rámec | Princip |
| -------------- | ------- |
| Design Thinking | Hledání řešení skutečných potřeb uživatele |
| Lean Startup | Build – Measure – Learn |
| Discovery-Driven Planning | Plánování založené na ověřování předpokladů |
| CRISP-DM | Životní cyklus datových a ML projektů |
| TDSP | Týmový proces realizace datových projektů |
| Cynefin | Volba přístupu podle složitosti problému |
| Effectuation | Postup od dostupných prostředků k dosažitelným cílům |
| Rapid Prototyping | Rychlé vytváření a ověřování prototypů |
