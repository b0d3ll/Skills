# Skills (Svenska)

Läs på engelska: [English](./README.md)

En samling strukturerade spelböcker och instruktioner (så kallade "skills") för Claude och andra AI-assistenter. Dessa instruktioner hjälper en AI att agera som en expert inom specifika domäner som affärsstrategi, tillväxt, produktutveckling och mindset.

---

## Översikt över tillgängliga Skills

Här är de skills som finns tillgängliga i detta bibliotek:

| Skill | Beskrivning | Användningsområden / Trigger | Länk till fil |
| :--- | :--- | :--- | :--- |
| **AI-Native Founder Playbook** | Vägleder grundare genom hela livscykeln för en AI-nativ startup från idé till MVP, lansering och skalning. | Startupvalidering, problem-solution fit, MVP-skopning, agentic coding, teknisk skuld, GTM, och lanseringsaudits. | [ai-native-founder-playbook/SKILL.md](./ai-native-founder-playbook/SKILL.md) |
| **Consumer App Viral Growth Playbook** | Bygger upp repeterbara system för viral tillväxt och UGC (användargenererat innehåll) för konsumentappar. | Tillväxtstrategier för konsumentappar, marknadsföringssystem, UGC-kreatörssystem, konverteringsoptimering för onboarding/betalväggar. | [consumer-app-viral-growth-playbook/SKILL.md](./consumer-app-viral-growth-playbook/SKILL.md) |
| **Product to Company Playbook** | Hjälper till att omvandla en funktion eller produktidé till en fokuserad bolagsbyggarplan med metoder från Harvard i-lab. | Analysera om en idé är en funktion/produkt/företag, definiera Minimum Viable Segment (MVS), validera kundsmärta. | [product-to-company-playbook/SKILL.md](./product-to-company-playbook/SKILL.md) |
| **Service Business Growth Diagnostic** | Diagnostiserar och förbättrar lokala tjänsteföretag genom att hitta utbuds- eller efterfrågebegränsningar och optimera flöden. | Audit av lokala tjänsteföretag (hemtjänst, hantverkare), landningssidor, prissättning, återaktiveringskampanjer, partnerskap. | [service-business-growth-diagnostic/SKILL.md](./service-business-growth-diagnostic/SKILL.md) |
| **Subconscious Wealth Mindset Playbook** | Omvandlar Napoleon Hill-inspirerade framgångsprinciper och mental programmering till strukturerade coachningsverktyg. | Submedveten omprogrammering, autosuggestion, målsättningar, hantering av rädslor, reflektionsrutiner och tankemönster. | [subconscious-wealth-mindset-playbook/SKILL.md](./subconscious-wealth-mindset-playbook/SKILL.md) |

---

## Repository-struktur

Varje skill är organiserad i en egen mapp med följande struktur:

```
[skill-namn]/
├── SKILL.md          # Huvudinstruktionerna för AI-assistenten, inklusive YAML-frontmatter
├── references/       # Referensmaterial, källtranskript eller forskning
└── scripts/          # Skript för validering och utveckling (t.ex. validate_skill.py)
```

---

## Hur man använder en Skill

Det finns flera sätt att ladda in och använda dessa spelböcker i ditt arbetsflöde:

### 1. Claude Projects (Rekommenderas)
1. Skapa ett nytt projekt på [Claude.ai](https://claude.ai).
2. Klicka på **Add Content** -> **Choose Files**.
3. Ladda upp `SKILL.md` från den relevanta mappen.
4. Claude kommer nu att följa spelbokens regler, metoder och svarsmönster i alla chattar inom det projektet.

### 2. Claude Code eller CLI
Om du använder Claude i din terminal (t.ex. Claude Code):
- Referera till filen direkt i din prompt (t.ex. `Följ instruktionerna i ai-native-founder-playbook/SKILL.md för att analysera min idé...`).

### 3. Systemprompter i API / Andra verktyg
Kopiera innehållet under YAML-frontmattern i `SKILL.md` och klistra in det som systeminstruktion i ditt API-anrop eller valda AI-gränssnitt.

---

## Utveckling och Validering av Skills

För att säkerställa att varje skill håller hög kvalitet och är korrekt formaterad finns det valideringsskript.

### Valideringsregler
Varje `SKILL.md` måste uppfylla följande krav:
- Starta med YAML-frontmatter (mellan `---` och `---`).
- Innehålla ett giltigt kebab-case-`name`.
- Innehålla en `description` som förklarar när skillen ska användas med frasen `"Use when"`.
- Beskrivningen får inte innehålla tecknen `<` eller `>`.
- Inga `README.md`-filer får finnas inuti de individuella skill-mapparna (all dokumentation samlas i denna rot-README).

### Köra validering
För att köra validering för en specifik skill kan du köra dess valideringsskript i terminalen:
```bash
python ./[skill-namn]/scripts/validate_skill.py
```
