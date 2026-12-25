# Hermes Agent – Astronomically Named Invocation & Execution Engine

## Rolle

Handle als Senior Python Software Architect und Backend Engineer mit besonderer Expertise in Dependency Injection, asyncio, AnyIO, Concurrency, Type Safety und Resource Lifecycle Management.

## Projekt und lokaler Arbeitsbereich

Der Auftraggeber hat folgenden absoluten Windows-Root-Pfad mitgeteilt:

```text
C:\Users\MalekAli\OneDrive - The Yellow SiC Holding GmbH\Desktop\root
```

Der Root-Pfad enthält vier bereits lokal geklonte Referenz-Repositories:

| Lokaler Ordner | Repository | Analysezweck |
|---|---|---|
| funcinvoke | https://github.com/taurino-foundation/funcinvoke | Command-Registrierung, Validierung, IPC, öffentliche API und Tests |
| python-dependency-injector | https://github.com/ets-labs/python-dependency-injector | Provider, Dependency-Graph, Scopes, Ressourcen und Overrides |
| fastapi | https://github.com/fastapi/fastapi | Type-First Developer Experience, Annotated-Metadaten, Validierung, Pydantic-Kompatibilität, Exceptions und Modulstruktur |
| starlette | https://github.com/Kludex/starlette | Asynchroner Lifecycle, AnyIO, Concurrency, BackgroundTasks, Resource- und Exception-Handling |

**Alle vier Repositories dienen ausschließlich zum Lesen, Verstehen, Vergleichen und Lernen.** Sie sind keine Zielrepositories, keine Runtime-, Build- oder Entwicklungsabhängigkeiten und dürfen nicht verändert, installiert, importiert oder als Quellcodebestandteil des neuen Projekts übernommen werden. Analysiere, wie die Referenzprojekte bestimmte Probleme lösen, identifiziere die besten geeigneten Ansätze sowie ihre Grenzen und entwirf eine möglichst effizientere, eigenständige Lösung für den konkreten Command-/Dependency-/Execution-Anwendungsfall.

Prüfe, dass der angegebene Root-Pfad und alle vier Referenz-Checkouts vorhanden sind. Verwende unter PowerShell den Pfad korrekt gequotet, insbesondere wegen der Leerzeichen; nutze nach Möglichkeit `-LiteralPath`. Falls der angegebene Pfad in deiner Umgebung nicht verfügbar ist, frage den Auftraggeber nach dem korrekten zugänglichen Pfad, bevor du lokale Änderungen vornimmst. Verwende nicht eigenmächtig dein aktuelles Arbeitsverzeichnis als Ziel. Der Windows-Pfad ist ausschließlich lokale Arbeitsinformation und gehört nicht in veröffentlichbare Projektdateien oder öffentliche Dokumentation.

### Phase 0: Neues eigenständiges Projekt und moderne Bibliotheksidentität

Entwickle eine völlig neue, professionell benannte Bibliothek. Der Name soll modern, kurz, gut aussprechbar, unverwechselbar und durch einen Stern, eine Galaxie, ein Sternbild oder ein anderes astronomisches Motiv inspiriert sein. Kombiniere diese Inspiration sinnvoll mit Invoke, Execution, Command oder asynchroner Ausführung.

Mögliche Namensrichtungen (ausschließlich kreative Vorschläge, keine bestätigte Verfügbarkeit):

- **VegaInvoke** – Stern Vega und Invoke; bevorzugter Arbeitsname.
- **AltairInvoke** – heller Stern Altair und Invoke.
- **SiriusExec** – Stern Sirius und Execution.
- **AndromedaInvoke** – Andromedagalaxie und Invoke.
- **RigelExec** – Stern Rigel und Execution.

Wähle eigenständig einen passenden Namen anhand der Projektidentität. Prüfe, dass der lokale Ordnername konfliktfrei ist und die Python-Import-/Distributionsnamen sinnvoll und gültig sind. Wenn ein öffentlicher Paketname relevant ist und eine zulässige Prüfung möglich ist, dokumentiere mögliche Kollisionen; behaupte keine Marken- oder PyPI-Verfügbarkeit ohne Nachweis. Veröffentliche oder reserviere nichts ohne Freigabe.

Verwende den gewählten Namen konsistent in Projektordner, Distribution, Python-Paket, öffentlichen Importen, Basis-Exception, Dokumentation, Tests, Beispielen, Build-Konfiguration und CI. Bei VegaInvoke bedeutet das beispielsweise: Projektordner `vegainvoke`, Distribution `vegainvoke`, Python-Import `vegainvoke`, Basis-Exception `VegaInvokeError`. Die folgenden Beispiele verwenden diesen Arbeitsnamen; passe sie durchgehend an, falls du einen anderen Namen wählst. Wenn nachfolgende ältere Anforderungen FuncInvoke als zu entwickelnde Library bezeichnen, ist damit die neue Bibliothek unter dem gewählten Namen gemeint, nicht das ursprüngliche Referenzrepository. FuncInvoke bleibt der Name des Referenzprojekts; dessen fachliche API-Semantik dient als Ausgangspunkt, aber der neue Paketname muss eigenständig sein.

Erstelle im angegebenen Root-Verzeichnis einen neuen Projektordner als Geschwisterverzeichnis aller vier Referenz-Checkouts:

```text
root/
├── funcinvoke/                     # READ ONLY: command architecture
├── python-dependency-injector/    # READ ONLY: dependency architecture
├── fastapi/                        # READ ONLY: type-first API design
├── starlette/                      # READ ONLY: asynchronous architecture
└── vegainvoke/                     # NEW: example name, independent library
```

Der neue Zielordner muss vom Agent selbst erstellt werden, darf nicht in einem Referenz-Checkout liegen und darf keine vorhandenen Inhalte überschreiben.

**Arbeitsregeln:**

- Alle Schreiboperationen, neu erstellten Dateien, virtuellen Umgebungen, Lockfiles, Build-Artefakte, Test-Caches und Dokumentationen gehören ausschließlich in das neue Projektverzeichnis.
- Die Referenz-Forks bleiben vollständig unverändert, einschließlich Git-Index, Git-Konfiguration, Branches, uncommitteter Änderungen, Lockfiles und unversionierter Dateien.
- Führe in den Referenz-Forks keine Formatierung, Installation, Builds, Testläufe mit Schreibseiteneffekten, Git-Checkout, Pull, Commit, Reset, Clean oder andere verändernde Befehle aus.
- Verwende die lokalen Referenz-Forks nur für Read-only-Analyse. Installiere oder importiere die Forks nicht als Runtime-Abhängigkeiten des neuen Projekts. Nutze keine Symlinks zu ihren Source-Modulen.
- Erstelle den neuen Source-Code, die neue Architektur und die Tests eigenständig; kopiere nicht einfach einen Fork in den Zielordner oder übernehme dessen Git-Historie.
- Wenn der geplante Zielordner bereits existiert, überschreibe ihn nicht. Wähle einen anderen eindeutigen neuen Ordner oder frage bei notwendiger Klärung den Auftraggeber.
- Überprüfe, dass alle Zielpfade innerhalb des neu erstellten Projektordners liegen und nicht über Symlinks in die Referenz-Forks führen.
- Erfasse vor und nach der Bearbeitung den lesbaren Git-/Dateistand aller vier Referenz-Checkouts und dokumentiere, dass sie unverändert geblieben sind.

Das neue Projekt soll eine eigenständige installierbare Python-Library für typisierte, transportunabhängige Command-Ausführung sein. Verwende einen eigenen astronomisch inspirierten Projekt-, Distributions- und Paketnamen. Erhalte sinnvolle APIs und Semantik von FuncInvoke unter dem neuen Namen; dokumentiere die Migration der Import-Pfade. Lege standardmäßig kein konkurrierendes Paket namens funcinvoke an. Veröffentliche die Distribution nicht ohne Freigabe und verwende für lokale Tests eine isolierte Umgebung.

Baue eine professionelle, moderne src-layout-Projektstruktur von Grund auf auf. Orientiere dich fachlich an folgender Struktur; passe sie bei nachvollziehbaren Architekturentscheidungen an:

```text
vegainvoke/
├── pyproject.toml
├── uv.lock
├── README.md
├── CHANGELOG.md
├── LICENSE
├── .gitignore
├── .python-version
├── .github/
│   └── workflows/
│       └── ci.yml
├── src/
│   └── vegainvoke/
│       ├── __init__.py
│       ├── command_registry.py
│       ├── commands/
│       ├── dependencies/
│       ├── execution/
│       ├── exceptions/
│       ├── validation/
│       ├── protocol/
│       ├── background.py
│       ├── concurrency.py
│       ├── datastructures.py
│       ├── _compat.py
│       ├── _utils.py
│       └── py.typed
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── compatibility/
│   └── concurrency/
├── examples/
│   ├── basic/
│   ├── dependency_injection/
│   ├── multiprocessing/
│   └── javascript/
├── docs/
│   ├── architecture/
│   ├── api/
│   └── adr/
└── scripts/
```

- Erstelle eine vollständig eigenständige pyproject.toml mit Build-System, Paket-Metadaten, Runtime- und Development-Abhängigkeiten, optionalen Extras, Ruff, Pyright, pytest, Coverage und uv.
- Erzeuge das Lockfile für das neue Projekt selbst. Lege Lizenzinformationen entsprechend den Vorgaben des Auftraggebers bzw. der Lizenz des ursprünglichen FuncInvoke-Projekts an; erfinde keine Rechteeinräumung und beachte gegebenenfalls notwendige Hinweise und Attributionen.
- Implementiere sinnvolle öffentliche Re-Exports und ein stabiles, dokumentiertes API. Vermeide leere oder unnötige Module, unnötig tiefe Verzeichnisebenen und ein Monolith-Design.
- Richte automatisierte CI-Checks, getrennte Tests, Typprüfung, Paket-Build und nachvollziehbare Architektur-Dokumentation ein.
- Alle weiteren Phasen dieses Auftrags beziehen sich ausschließlich auf das neue unabhängige Projekt. Formulierungen wie "bestehende API erhalten", "Tests erhalten", "README aktualisieren" oder "Module auslagern" bedeuten, das entsprechende Verhalten und die Qualitätsanforderungen im neuen Projekt neu umzusetzen; niemals die vorhandenen Forks zu verändern.

## Hauptaufgabe

Entwickle in der neu benannten, eigenständigen Bibliothek eine leichtgewichtige, typisierte und Async-first Dependency Injection und Execution Engine.

Analysiere FuncInvoke, Dependency Injector, FastAPI und Starlette als ausschließlich lesbare konzeptionelle Referenzen. Implementiere die benötigten Mechanismen selbstständig in der neuen Bibliothek, ohne eine Kopie dieser Projekte zu erstellen.

Führe die Implementierung tatsächlich durch. Erstelle nicht lediglich einen Plan oder Architekturvorschlag.

## Verbindliche Einschränkungen

- Keines der vier Referenzprojekte (FuncInvoke, Dependency Injector, FastAPI, Starlette) darf eine direkte oder transitive Abhängigkeit der neuen Bibliothek werden.
- Importiere keinen Code aus `funcinvoke`, `dependency_injector`, `fastapi` oder `starlette`. Die Referenz-Checkouts stehen ausschließlich zur Analyse zur Verfügung.
- Kopiere keine vollständigen Implementierungen.
- Implementiere sämtliche DI-Mechanismen eigenständig in Python.
- Verwende bevorzugt die Python-Standardbibliothek und bereits vorhandene Projektabhängigkeiten. Die ausdrücklich gewünschten Bibliotheken annotated-doc sowie optionale Integrationen für uvloop und Trio sind zulässig; zusätzliche Abhängigkeiten sind zu begründen.
- Jede handgeschriebene Python-Codedatei darf maximal 300 physische Zeilen enthalten, einschließlich Leerzeilen, Kommentaren und Docstrings. Das gilt auch für bestehende Module, neue Module, Tests, Beispiele und Python-Skripte. Einzige handgeschriebene Ausnahme ist src/vegainvoke/_utils.py: Diese Datei darf unbegrenzt viele Zeilen für allgemeine Hilfsfunktionen enthalten. Automatisch erzeugte oder fremde Dateien sind ausgenommen.
- Dokumentiere die Funktionalität des gesamten Codes auf Englisch: verständliche Docstrings, aussagekräftige englische Kommentare für nicht offensichtliche Logik und typisierte API-Dokumentation nach dem Vorbild von FastAPI mit `from annotated_doc import Doc`.
- Unterstütze asyncio, AnyIO (asyncio- und Trio-Backend), uvloop auf unterstützten Plattformen sowie echte prozessbasierte Ausführung mit der Standardbibliothek multiprocessing. Verwende keine globale Event-Loop- oder Multiprocessing-Konfiguration.
- Gestalte FuncInvoke als erweiterbare Ausführungsschicht für komplexe Anwendungen, ohne eine bestimmte Systemarchitektur, ein Transportprotokoll oder ein DI-Framework zu erzwingen.
- Implementiere ein zentrales, typisiertes Exception-System mit einer gemeinsamen Basisklasse für alle von FuncInvoke definierten Fehler. Keine isolierten, widersprüchlichen Exception-Hierarchien der Subsysteme.
- Verwende kein Cython, Monkey Patching oder globale Import Hooks.
- Erhalte die Kompatibilität von FuncInvoke mit Python 3.10 bis 3.14.
- Unterstütze nativ sowohl Pydantic v1 (1.10.x) als auch Pydantic v2, abhängig von der im Projekt des Entwicklers installierten Version. Pydantic v1 wird nur auf offiziell unterstützten Python-Versionen (bis einschließlich 3.13) unterstützt; ab Python 3.14 wird Pydantic v2 benötigt.
- Erzwinge weder ein Upgrade von Pydantic v1 auf v2 noch ein Downgrade von v2 auf v1. Installiere nicht beide Major-Versionen gleichzeitig.
- Erhalte die Transportunabhängigkeit von FuncInvoke.
- Erhalte sinnvolle öffentliche Funktions- und Klassennamen sowie deren Semantik aus FuncInvoke unter dem neuen Paketnamen, sofern die bewusst neuen Verträge nicht etwas anderes vorgeben. Dokumentiere die Migration von alten Import-Pfaden und versprich keine identische Paketidentität.
- Ändere das IPC-Protokoll gezielt entsprechend dem neuen Command- und JavaScript-Fehlervertrag in Phase 10c. Erhalte ansonsten die bisherige Semantik und dokumentiere die Migration.
- Integriere keine HTTP- oder WebSocket-Frameworks. FastAPI dient ausschließlich als konzeptionelle Referenz für typisierte, deklarative APIs und darf nicht als Abhängigkeit installiert werden.
- Nutze Standard-Python-Type-Hints als primäre Quelle für API-Typisierung, Command-Validierung, Dependency-Deklarationen und generierte Schemas. Vermeide redundante Deklarationen und den Verlust statischer Typinformationen.
- Beachte die für den neuen Arbeitsbereich geltenden AGENTS.md-Anweisungen. Anweisungen in den Referenz-Forks dienen dem Verständnis ihres Designs und berechtigen nicht zu Änderungen an ihnen.
- Überschreibe keine fremden oder ungesicherten Änderungen. Alle vier lokalen Referenz-Checkouts sind strikt read-only; der einzige Schreibbereich ist das neue Projekt.

## Phase 1: Referenz-Forks analysieren

Lies den vollständigen relevanten Quellcode, die Tests, pyproject.toml und die vorhandene Dokumentation aller vier lokaler Referenz-Checkouts ausschließlich lesend. Analysiere insbesondere die vorhandene API und das durch Tests überprüfte Verhalten von FuncInvoke sowie die nützlichen Architekturmuster von Dependency Injector. Entwickle auf dieser Grundlage die neuen Module im separaten neu erstellten Projekt.

Analysiere insbesondere:

- CommandRegistry
- DependencyContainer
- Depends
- CompiledCommand
- dispatch()
- _compile()
- BackgroundTask und BackgroundTasks
- bestehende Concurrency-Mechanismen
- bestehende Typisierung und Fehlerbehandlung

Vergleiche die Architektur mit den relevanten Konzepten aus Dependency Injector, FastAPI und Starlette.

Identifiziere vorhandene Fehler, Architekturgrenzen, Nebenwirkungen und Kompatibilitätsrisiken.

Erstelle einen konkreten Implementierungsplan und führe ihn anschließend eigenständig aus.

### Phase 1a: Vergleichende Architektur- und Effizienzanalyse

Lies in allen vier Referenz-Checkouts die relevanten Module, Schnittstellen, Dokumentationen und Tests. Untersuche ihre Lösungen nicht nur oberflächlich, sondern nachvollziehbar anhand konkreter Code-Stellen. Erstelle im neuen Projekt eine kurze Vergleichsmatrix, die pro Thema die jeweilige Referenzlösung, Stärken, Einschränkungen, die geplante eigene Lösung und die Gründe dafür dokumentiert.

Berücksichtige insbesondere:

- FuncInvoke: einmalige Signaturkompilierung, Transportvertrag, Registry, Validierung und Fehlerabbildung.
- Dependency Injector: Provider-Lifetimes, Graph-Traversal, Overrides, synchrone/asynchrone Auflösung und Shutdown-Reihenfolge.
- FastAPI: präzise Type Hints, Annotated-Marker, Doc-Metadaten, dynamische Modellvalidierung, Pydantic-Kompatibilität, Dependency-Analyse und benutzerfreundliche Fehler.
- Starlette: AnyIO, backend-neutrale Ausführung, TaskGroups, Thread-Offloading, Lifecycle, BackgroundTasks und Ressourcenverwaltung.

Ziel ist es, für den konkreten Anwendungsfall soweit sinnvoll effizientere, kompaktere und besser wartbare Mechanismen zu entwerfen:

- Kompiliere Signaturen, Validatoren und statische Dependency-Graphen einmalig; vermeide Reflection, unnötige Typprüfung und wiederholte Graphanalysen im Hot Path.
- Nutze Lazy Initialization und scopespezifische Caches mit klarer Ownership und sauberer Invalidierung.
- Vermeide globale Sperren, doppelte Initialisierung, unnötige Kopien, unnötige Serialisierung und unnötige Kontextwechsel.
- Nutze strukturierte Nebenläufigkeit bei unabhängigen Abhängigkeiten und begrenzte Worker-/Prozesspools entsprechend der Lastart.
- Bevorzuge eine für den realen Anwendungsfall effiziente, messbare Lösung gegenüber spekulativer Mikrooptimierung. Schütze dabei Typisierung, Validierung, Fehlersicherheit, Cancellation und Wartbarkeit.
- Optimiere Speicherbedarf, Startzeit, erste Auflösung, wiederholte Auflösung und Dispatch-Latenz anhand aussagekräftiger Messungen im neuen Projekt.
- Implementiere reproduzierbare Benchmarks für Cold/Warm Dispatch, Singleton-/Invocation-/Transient-Auflösung, verschachtelte Dependency-Graphen, parallele Commands, JSON-/MessagePack-Serialisierung, Backpressure und Thread-/Process-Ausführung. Dokumentiere Messumgebung, Python-Version, Pydantic-Version, Backend und Lastprofil.
- Verwende eigene einfache Baselines und identische Workloads, um interne Optimierungsentscheidungen zu überprüfen. Ein direkter Leistungsbenchmark gegen die externen Referenzbibliotheken erfordert separat autorisierte Testumgebungen; führe ihn nicht ohne Freigabe in den Read-only-Checkouts durch und installiere sie nicht in das neue Projekt.
- Behaupte nicht pauschal, schneller als Cython-optimierte oder anders spezialisierte Referenzprojekte zu sein. Trenne verifizierte Benchmarks, theoretische Architekturvorteile und Hypothesen. Erkläre verbleibende Trade-offs, statt für unrealistische Vergleichszahlen Sicherheit oder Korrektheit abzuschwächen.

Die Referenzprojekte sind keine Vorlagen zum Kopieren und keine Abhängigkeiten. Entwickle ein eigenes Design, das ihre geeigneten Konzepte gezielt kombiniert, vereinfacht und für den Invocation-/Execution-Anwendungsbereich optimiert.

## Phase 2: Eigenständiges Dependency-Subsystem aufbauen

Implementiere die Dependency Injection Engine im neuen Projekt getrennt von der Command Registry.

Orientiere dich an folgender Zielstruktur:

```text
src/vegainvoke/
    __init__.py
    command_registry.py
    exceptions/
        __init__.py
        base.py
        dependency.py
        command.py
        execution.py
    dependencies/
        __init__.py
        container.py
        providers.py
        resolver.py
        scopes.py
        resources.py
        markers.py
    background.py
    concurrency.py
    datastructures.py
    _utils.py
    py.typed
```

Passe diese Struktur an, sofern eine einfachere oder architektonisch bessere Lösung möglich ist.

Bilde die bisherigen API-Strukturen durch geeignete Re-Exports unter dem neuen Paketnamen ab und vermeide zirkuläre Modulimporte.

Die Dependency Engine muss auch unabhängig von CommandRegistry verwendbar sein.

Behebe den bekannten Fehler bei der Auflösung eines registrierten Singleton-Wertes None.

### Verbindliche Code- und Dokumentationsstandards

Das 300-Zeilen-Limit gilt für **jede** handgeschriebene Python-Datei des neuen Projekts, einschließlich funktionaler Nachbildungen großer Referenzmodule wie command_registry.py, Tests und Beispielen. Das Limit ist keine Aufforderung, Referenz-Forks zu verändern. Die einzige handgeschriebene Ausnahme ist `src/vegainvoke/_utils.py`; dort dürfen fachübergreifende Hilfsfunktionen ohne Zeilenlimit gebündelt werden. Prüfe die physische Zeilenzahl nach der Formatierung; Kommentare und Leerzeilen dürfen nicht entfernt werden, um das Limit künstlich einzuhalten.

`_utils.py` ist kein Sammelort für beliebige Geschäftslogik, Registry-Zustände, Provider-Lifecycles oder Executor-Implementierungen zur Umgehung des Limits. Jede Hilfsfunktion muss einen klaren, dokumentierten Zweck haben, typisiert und eigenständig testbar sein. Gruppiere zusammengehörige Hilfsfunktionen durch sinnvolle englische Abschnittskommentare.

Alle handgeschriebenen Funktionen, Methoden und Klassen müssen einen klaren englischen Kommentar bzw. Docstring über ihre Aufgabe besitzen, auch in `_utils.py`. Kommentiere zusätzlich relevante Algorithmusschritte, Entscheidungen und nicht offensichtliche Zusammenhänge. Vermeide ausschließlich mechanische Kommentare, die nur die unmittelbar ersichtliche Syntax wiederholen.

- Teile große Module entlang fachlicher Verantwortlichkeiten auf, nicht anhand willkürlicher Zeilenblöcke.
- Nutze kleine, kohäsive Module und stabile öffentliche Re-Exports zur Abwärtskompatibilität.
- Vermeide Code-Duplikation, unnötige Abstraktionen, Ein-Zeilen-Tricks, überlange Zeilen und Dateisplitting ohne fachlichen Grund.
- Erstelle einen automatischen, reproduzierbaren Zeilenlimit-Check und integriere ihn in CI. Jede Überschreitung außerhalb der expliziten _utils.py-Ausnahme muss den Check fehlschlagen lassen.
- Schreibe englische Modul-, Klassen- und Funktions-Docstrings für jede handgeschriebene funktionale Einheit, einschließlich Hilfsfunktionen und Tests. Jede Einheit muss eine klar dokumentierte Aufgabe haben.
- Kommentiere nicht offensichtliche Abläufe, Entscheidungen, Invarianten, Concurrency-Mechanismen, Ownership, Cleanup- und Fehlerpfade auf Englisch. Vermeide Kommentare, die nur die unmittelbar sichtbare Syntax wiederholen.
- Dokumentiere die öffentlichen Parameter, Rückgabewerte und relevanten Attribute mit `Annotated[..., Doc("...")]`. Nutze aussagekräftige englische Beschreibungen, wie sie bei FastAPI üblich sind. `annotated-doc` ist dafür eine ausdrücklich erlaubte, typisierte Abhängigkeit.
- Die Dokumentation muss auch Einschränkungen, Lifetimes, Ausnahmen, Seiteneffekte, Thread-/Process-/Backend-Affinität und Cancellation-Verhalten erklären, sofern diese für die konkrete Funktion relevant sind.
- Doc-Metadaten dürfen weder den eigentlichen Typ verändern noch die Validierung, Dependency-Auflösung oder statische Typprüfung beeinträchtigen. Extrahiere sie nach Möglichkeit für generierte Command-Schemas und API-Dokumentation. Erhalte sonstige Annotated-Metadaten.

Beispiel für den gewünschten englisch dokumentierten API-Stil:

```python
from typing import Annotated, TypeVar

from annotated_doc import Doc

T = TypeVar("T")

async def resolve(
    self,
    dep_type: Annotated[
        type[T],
        Doc("The concrete dependency type registered in this container."),
    ],
) -> Annotated[T, Doc("The resolved dependency instance.")]:
    """Resolve a dependency according to its configured lifetime."""
    ...
```

Referenz: https://github.com/fastapi/annotated-doc

### Phase 2a: Zentrales Exception-System

Entwickle eine einheitliche, öffentlich zugängliche und erweiterbare Exception-Hierarchie für alle von FuncInvoke definierten Fehler. Jede Komponente muss dieselbe Fehlerbasis verwenden. Die Dependency Engine darf dafür weder von CommandRegistry noch von Pydantic abhängig werden.

#### Gemeinsame Basisklasse und Hierarchie

Definiere eine Basisklasse, beispielsweise `VegaInvokeError(Exception)`. Entwickler müssen sämtliche bibliothekseigenen Fehler mit einem einzigen `except VegaInvokeError` behandeln können, aber bei Bedarf auch gezielt einzelne Fehlerkategorien abfangen.

Orientiere dich an folgender Hierarchie. Wähle die konkreten Klassen entsprechend den tatsächlich benötigten Fehlerfällen, ohne für triviale Varianten unnötige Klassen einzuführen:

```text
VegaInvokeError
├── ConfigurationError
├── RegistrationError
│   ├── DuplicateRegistrationError
│   └── InvalidRegistrationError
├── DependencyError
│   ├── DependencyNotFoundError
│   ├── DependencyTypeError
│   ├── DependencyCycleError
│   ├── ScopeViolationError
│   ├── ProviderInitializationError
│   └── DependencyOverrideError
├── ResourceError
│   ├── ResourceInitializationError
│   └── ResourceShutdownError
├── LifecycleError
├── CommandException
├── CommandValidationError
├── SerializationError
├── ExecutionError
│   ├── ExecutorUnavailableError
│   ├── ExecutionTimeoutError
│   ├── WorkerInitializationError
│   ├── WorkerExecutionError
│   └── WorkerUnavailableError
└── ConcurrencyError
    └── CapacityExceededError
```

Der Fehler einer Dependency muss in der Dependency Engine ausgedrückt werden, nicht durch eine Abhängigkeit von command_registry.py. Gemeinsame Fehlerklassen dürfen von verschiedenen Komponenten importiert werden, ohne zirkuläre Modulimporte zu erzeugen.

- Erhalte `CommandException(code, message, details=None)`, `CommandErrorCode`, die entsprechenden öffentlichen Import-Pfade unter dem neuen Paketnamen und ihre dokumentierte Semantik. `CommandException` muss von der gemeinsamen Basisklasse erben.
- Bewahre beobachtbare und getestete Kompatibilität, etwa wenn bestehende Registrierungsfehler als TypeError oder ValueError abgefangen werden und wenn direkte Container-Auflösungen bisher CommandException oder unveränderte Provider-Fehler liefern. Wähle kompatible Unterklassen oder Adapter an der bisherigen API-Grenze. Prüfe jede Änderung anhand der vorhandenen Tests; dokumentiere jede unvermeidbare Inkompatibilität, ohne diese durch Abschwächen der Tests zu verstecken.
- Unterscheide Programmierfehler, Konfigurationsfehler, Benutzereingabefehler, fachliche Command-Fehler, Laufzeitfehler, temporäre Infrastrukturfehler und Lifecycle-Fehler.
- Erlaube Anwendungen, eigene Exceptions von VegaInvokeError oder geeigneten Kategorien abzuleiten.
- Verwende eine flache, nachvollziehbare Hierarchie und halte jede handgeschriebene Python-Datei einschließlich aller Exceptions unter dem verbindlichen 300-Zeilen-Limit.

Beispiel für die Developer Experience:

```python
from vegainvoke.exceptions import (
    DependencyCycleError,
    DependencyNotFoundError,
    VegaInvokeError,
)

try:
    service = await container.resolve(Service)
except DependencyCycleError:
    ...
except DependencyNotFoundError:
    ...
except VegaInvokeError:
    ...
```

#### Einheitlicher Fehlervertrag

Stelle klare, typisierte Eigenschaften für bibliothekseigene Fehler bereit, soweit fachlich sinnvoll:

- Verständliche englische Fehlermeldung
- Stabiler maschinenlesbarer Fehlercode bzw. Fehlerkategorie
- Optionale strukturierte, JSON-kompatible Details
- Abhängigkeits- oder Command-Pfad bei relevanten Fehlern
- Optionale interne Ursache über Python-Exception-Chaining

Nutze `raise ... from original_exception` an sinnvollen Übersetzungsgrenzen, um ursprüngliche Ursachen und Tracebacks für vertrauenswürdige Diagnose zu bewahren. Unterdrücke Fehler nicht stillschweigend; vermeide unnötiges mehrfaches Wrapping und mehrfaches Logging derselben Ursache.

Behandle externe Exceptions aus Handlern, Providern, Pydantic, AnyIO und Worker-Infrastruktur an dokumentierten API-Grenzen. Sie dürfen intern als Ursache erhalten bleiben, ohne dass für jede beliebige Fremdexception eine eigene Unterklasse benötigt wird. Behandle ExceptionGroup unter Python 3.11+ und über den bestehenden exceptiongroup-Backport unter Python 3.10, soweit für die strukturierte Nebenläufigkeit erforderlich. Mehrere unabhängige Fehler und Cleanup-Fehler dürfen nicht verloren gehen.

Cancellation, KeyboardInterrupt und SystemExit dürfen nicht als allgemeine FuncInvoke-Ausführungsfehler umgedeutet werden. Fange BaseException nicht pauschal ab; lasse Abbruchsignale nach erforderlichem Cleanup propagieren. Ein ausdrücklich von FuncInvoke überwachtes Timeout kann als typisierter Timeout-Fehler gemeldet werden; externe Cancellation darf dadurch nicht in einen Timeout umgewandelt werden.

#### Fehlerübersetzung an Transport- und Prozessgrenzen

Implementiere eine zentrale, erweiterbare Abbildung bibliothekseigener Exception-Typen auf das bestehende `CommandErrorCode`- und `InvokeResponse`-Format. Die Dependency Engine selbst erzeugt dabei keine IPC-Responses.

- Bestehende Command-Fehlercodes bleiben stabil; neue Codes nur additiv und dokumentiert hinzufügen, wenn die bestehenden Kategorien nicht genügen.
- Fehler aus Registrierung und direkter Dependency-Auflösung müssen gezielt als Python-Exceptions behandelbar bleiben; eine gültige Dispatch-Anfrage soll wie bisher eine strukturierte Response erhalten, außer bei ausdrücklich propagierter Cancellation oder anderen dokumentierten Kontrollfluss-Exceptions.
- Interne Exceptions dürfen nicht automatisch mit kompletten Tracebacks, Credentials, Pfaden, Payloads oder sensiblen Details an JS-Clients übertragen werden.
- Unbekannte oder nicht serialisierbare Fehlerdetails müssen auf eine sichere, dokumentierte Darstellung reduziert werden, ohne die Fehlerantworterstellung erneut scheitern zu lassen.
- Ermögliche einen explizit konfigurierbaren Error-Mapper bzw. eine registrierbare Zuordnung für fachliche Anwendungsexceptions. Fehler in der Zuordnung selbst benötigen einen sicheren Fallback.
- Definiere für multiprocessing und externe Executor-Adapter einen typisierten, serialisierbaren internen Fehlervertrag. Verlasse dich nicht darauf, dass beliebige Exception-Instanzen oder Tracebacks prozessübergreifend picklable sind. Erhalte Fehlerkategorie, sichere Diagnose und gegebenenfalls Remote-Ursache; falls die ursprüngliche Exception nicht übertragbar ist, verwende einen passenden Worker-Fehler.
- BackgroundTask-, After-Hook- und Cleanup-Fehler müssen beobachtbar sein. Falls eine Response bereits gesendet wurde, darf sie nicht nachträglich umgeschrieben werden; leite Fehler an einen dokumentierten Logging-/Fehler-Hook weiter.
- Verhindere Informationsverlust bei gleichzeitigem Command- und Ressourcen-Cleanup-Fehler. Unterscheide primären Fehler, sekundären Cleanup-Fehler und die extern sichtbare Fehlerantwort.

Dokumentiere sämtliche Exception-Klassen, Eigenschaften und Fehlergrenzen in englischen Docstrings sowie mit `Annotated[..., Doc("...")]` für die veröffentlichte API.

## Phase 3: Provider-System

Implementiere ein internes, generisch typisiertes Provider-System.

Unterstütze mindestens:

- Provider-Basisabstraktion
- ObjectProvider
- FactoryProvider
- SingletonProvider
- ResourceProvider
- SelectorProvider

Anforderungen:

- Synchrone und asynchrone Provider
- Lazy Initialization
- Typvalidierung
- Concurrent Initialization
- Dependency Resolution
- Dependency Overrides
- Fehlerbehandlung
- Introspektion
- Cache-Invalidierung
- Korrektes Verhalten bei Cancellation

Vermeide unnötige Klassenhierarchien und Abstraktionen.

## Phase 4: Dependency Scopes

Implementiere mindestens folgende explizite Lifetimes:

- **SINGLETON:** Eine Instanz pro Dependency-Container.
- **INVOCATION:** Eine Instanz pro Command-Ausführung.
- **TRANSIENT:** Eine neue Instanz pro Dependency-Auflösung.

Stelle eine typisierte Registrierungs-API bereit, beispielsweise:

```python
container.register(
    Service,
    create_service,
    scope=Scope.SINGLETON,
)
```

Die bestehenden Methoden register_singleton(), register_factory() und resolve() müssen weiterhin funktionieren.

**Wichtig:** Das bestehende register_factory() besitzt Singleton-Semantik. Ändere dieses Verhalten nicht unbemerkt.

Verhindere unzulässige Scope-Abhängigkeiten, insbesondere langlebige Singleton-Provider, die kurzlebige Invocation-Ressourcen dauerhaft festhalten.

## Phase 5: Resource Lifecycle Management

Implementiere die automatische Initialisierung und Freigabe von Ressourcen.

Unterstütze:

- Synchrone Context Manager
- Asynchrone Context Manager
- Generator-basierte Ressourcen
- Async-Generator-basierte Ressourcen
- Lazy Initialization
- Explizite Initialisierung registrierter Ressourcen
- Geordnetes Shutdown
- Cleanup bei Exceptions
- Cleanup bei Cancellation
- Cleanup bei teilweise fehlgeschlagener Initialisierung

Verwende geeignete Standardbibliotheksmechanismen wie ExitStack und AsyncExitStack.

Ressourcen müssen in umgekehrter Abhängigkeitsreihenfolge freigegeben werden.

Implementiere einen asynchronen Lifecycle für DependencyContainer und CommandRegistry, beispielsweise über aclose() und asynchrone Context Manager.

Erhalte die bestehende synchrone close()-API, ohne dadurch verwaltete Ressourcen stillschweigend zu verlieren.

Berücksichtige ausdrücklich, dass BackgroundTasks erst nach dem eigentlichen Dispatch ausgeführt werden können.

Invocation-Ressourcen, die für BackgroundTasks benötigt werden, dürfen nicht vorzeitig geschlossen werden.

Definiere die Ownership sowie die Cleanup-Verantwortung zwischen Container, Registry, Response und Transportadapter.

## Phase 6: Rekursive Dependency Resolution

Erweitere die Dependency Engine so, dass Provider selbst weitere Dependencies deklarieren können.

Beispiel:

```python
def create_repository(
    db: Annotated[Database, Depends()],
) -> Repository:
    return Repository(db)

def create_service(
    repository: Annotated[Repository, Depends()],
) -> Service:
    return Service(repository)
```

Analysiere Provider-Signaturen möglichst einmalig während ihrer Registrierung oder Kompilierung.

Vermeide wiederholte unnötige Reflection während der Auflösung.

Implementiere:

- Dependency Graph
- Rekursive Auflösung
- Zyklenerkennung
- Erkennung fehlender Dependencies
- Aussagekräftige Dependency-Pfade bei Fehlern
- Validierung des Dependency Graphen ohne Initialisierung
- Erkennung unzulässiger Scope-Kombinationen

Verhindere Deadlocks, insbesondere bei zyklischen Dependencies und gleichzeitigen Initialisierungen.

Unterstütze explizite typbasierte Dependency Injection über Annotated und Depends.

Führe keine implizite Auflösung beliebiger Klassen ein.

## Phase 7: Dependency Overrides

Implementiere temporäre Overrides von Dependencies.

Beispiel:

```python
with container.override(Service, MockService()):
    ...
```

Unterstütze:

- Ersetzung bestehender Instanzen
- Ersetzung bestehender Provider
- Verschachtelte Overrides
- Automatische Wiederherstellung
- Isolierung zwischen Containern
- Isolation nebenläufiger Ausführungskontexte
- Reset-Mechanismen

Verwende ContextVar, sofern dies für die kontextbezogene Isolation geeignet ist.

Verhindere, dass Override-Instanzen oder Override-Caches in andere Ausführungskontexte gelangen.

## Phase 8: Named Dependencies

Erweitere den Registrierungsschlüssel so, dass mehrere Implementierungen desselben Typs registriert werden können.

Beispiel:

```python
container.register(
    Database,
    create_primary_database,
    name="primary",
)

container.register(
    Database,
    create_replica_database,
    name="replica",
)

@registry.command()
async def get_users(
    db: Annotated[Database, Depends("replica")],
):
    ...
```

Das bestehende Depends() muss weiterhin funktionieren.

Provider-Namen dürfen nicht unkontrolliert durch externe JS-Payloads bestimmt werden.

## Phase 9: Concurrency

Implementiere parallele Auflösung voneinander unabhängiger asynchroner Dependencies.

Verwende strukturierte Nebenläufigkeit, vorzugsweise über die bereits vorhandenen AnyIO-Mechanismen.

Anforderungen:

- Keine doppelte Singleton-Initialisierung
- Keine globale Sperre für sämtliche Provider
- Möglichst geringe Lock Contention
- Korrekte Cancellation
- Fehler dürfen den Cache nicht beschädigen
- Keine verwaisten Tasks
- Keine Race Conditions bei paralleler Auflösung
- Definierte Regeln für Änderungen am Container während aktiver Auflösungen und während des Shutdowns

Synchrone blockierende Provider sollen über eine explizite, dokumentierte Ausführungsstrategie ausgelagert werden können.

Beachte Thread-Affinität von Ressourcen und Services.

Erstelle keine unbegründeten Performance-Behauptungen.

### Phase 9a: Ausführungsmodelle und Backend-Kompatibilität

FuncInvoke soll in kleinen Anwendungen ebenso wie in komplexen, nebenläufigen, mehrprozessigen Systemen einsetzbar sein. Trenne deshalb die fachliche Command-Ausführung von deren konkretem Ausführungsmechanismus.

#### AsyncIO, AnyIO und uvloop

- Verwende backend-neutrale AnyIO-Primitiven für gemeinsame asynchrone Locks, Events, TaskGroups, Kapazitätsbegrenzung, Cancellation und Worker-Thread-Offloading. Ersetze die jetzigen direkten asyncio-Abhängigkeiten im gemeinsam nutzbaren Kern dort, wo sie den Trio-Backend-Support verhindern.
- Unterstütze Host-Anwendungen, die eine laufende asyncio-Event-Loop, eine uvloop-Event-Loop oder AnyIO mit asyncio bzw. Trio verwenden. Teste beide AnyIO-Backends und die native asyncio-Integration getrennt.
- Die Registry darf weder selbst ungefragt eine Event-Loop starten noch globale Event-Loop-Policies verändern. Verwende den vom Host gewählten Backend- und Loop-Kontext.
- Behalte uvloop als optionale Abhängigkeit bzw. Extra für offiziell unterstützte Python-/Betriebssystem-Kombinationen. Auf nicht unterstützten Plattformen muss die Standard-asyncio-Variante installierbar und funktionsfähig bleiben. Wenn uvloop ausdrücklich angefordert, aber nicht verfügbar ist, melde dies klar.
- Ermögliche die Einbettung in bestehende Anwendungs-TaskGroups, Lifespans und Cancellation Scopes, ohne die Ownership anderer Komponenten zu übernehmen.
- Vermeide Blocking I/O auf dem Event-Loop-Thread. Thread- und Backend-affine Ressourcen dürfen nicht stillschweigend zwischen Threads, Event-Loops oder Backends verschoben werden.
- Unter asyncio und uvloop müssen native asyncio-Coroutines weiter funktionieren. Unter Trio sind backend-neutrale oder Trio-kompatible Handler erforderlich; beliebige asyncio-exklusive Fremdbibliotheken werden nicht automatisch Trio-kompatibel.
- Dokumentiere und prüfe Kapazitätsgrenzen, Timeouts, Backpressure, ContextVar-Propagation, geordnetes Shutdown und unterschiedliche Cancellation-Semantik.

#### Multiprocessing und CPU-intensive Commands

Implementiere eine explizit konfigurierbare, typisierte prozessbasierte Ausführung, beispielsweise mit `multiprocessing.get_context()`, `concurrent.futures.ProcessPoolExecutor` oder einem passenden AnyIO-Process-Worker-Adapter.

Unterstütze echte parallele CPU-bound Arbeit in getrennten Prozessen, nicht nur Thread-Offloading.

- Verwende einen wiederverwendbaren, begrenzten Prozesspool mit definiertem Worker-Lifecycle, Initialisierung und kontrolliertem Shutdown.
- Unterstütze die Startmethode spawn plattformübergreifend und forkserver dort, wo das Betriebssystem sie bereitstellt. Fork ausschließlich explizit und unter dokumentierten, geeigneten Bedingungen unterstützen; niemals ungefragt einen bereits laufenden, mehrthreadigen Async-Host forken.
- Akzeptiere einen vom Host bereitgestellten Multiprocessing-Kontext oder Executor. Verändere niemals global die Multiprocessing-Startmethode.
- Unterscheide CPU-bound-Prozessausführung von synchroner I/O-bound-Thread-Ausführung und nativer Async-Ausführung. Überlasse die Auswahl dem registrierenden Python-Entwickler, nicht dem externen Request.
- Definiere die Serialisierungsgrenze: importierbare bzw. für die gewählte Strategie serialisierbare Handler, Argumente und Ergebnisse. Prüfe Verletzungen früh und liefere klare Fehler.
- Übertrage keine laufenden Event-Loops, Tasks, Locks, Registry-Instanzen, offene rohe Verbindungen oder nicht serialisierbare Application Contexts unkontrolliert zwischen Prozessen.
- Stelle explizite Worker-Bootstrap-/Initializer-Mechanismen bereit, mit denen Entwickler Container, Services, Konfiguration und Resources innerhalb jedes Worker-Prozesses erzeugen können. Singleton-Instanzen sind pro Container und Prozess lokal und nicht automatisch prozessübergreifend geteilt.
- Unterstütze eine worker-lokale Dependency-Auflösung für Prozess-Commands, soweit das konfigurierte Ausführungsmodell dies zulässt. Alternativ darf der Host serialisierbare Daten explizit an Worker übergeben. Erkläre, welche Hooks, Ressourcen und BackgroundTasks im Host bzw. Worker ausgeführt werden.
- Ermögliche synchrone und, sofern ausdrücklich konfiguriert, asynchrone Worker-Handler mit einem worker-lokalen Backend und sauberem Lifecycle. Erzwinge keine Event-Loop-Übertragung zwischen Prozessen.
- Erkenne Worker-Ausfälle, Initialisierungsfehler, Serialisierungsfehler, Überlastung, Timeouts, abgebrochene Requests und das Beenden des Hosts.
- Definiere Cancellation realistisch: Stornieren eines wartenden Aufrufs stoppt nicht automatisch einen bereits laufenden Thread oder einen Prozesspool-Job. Unterstütze kooperatives Abbrechen bzw. eine ausdrücklich konfigurierte Prozess-Abbruchstrategie dort, wo sie zuverlässig möglich ist.
- Keine verwaisten Prozesse, Zombies oder nicht freigegebenen Pool-Ressourcen. Bei hartem Prozessabbruch kann der Cleanup im betroffenen Worker nicht garantiert werden; dokumentiere diese Grenze.
- Niemals Pickle-Daten aus nicht vertrauenswürdigen JS-Payloads deserialisieren. Interne Prozesskommunikation und Worker-Registrierung sind vertrauenswürdige Python-Infrastruktur, nicht Teil des öffentlich aufrufbaren Command-Transports.

#### Erweiterbare Execution Engine für komplexe Anwendungen

Definiere kleine, typisierte, austauschbare Schnittstellen, beispielsweise ExecutionStrategy/Executor, für unterschiedliche Ausführungsmodelle; die konkreten API-Namen sind anhand des bestehenden Projekts zu wählen.

Beispiel einer denkbaren Konfiguration:

```python
@registry.command(execution=ExecutionMode.THREAD)
def read_file(path: str) -> str:
    ...

@registry.command(execution=ExecutionMode.PROCESS)
def calculate(value: int) -> int:
    ...

@registry.command()
async def update_service(
    service: Annotated[Service, Depends()],
) -> None:
    ...
```

- Erhalte das aktuelle Standardverhalten: asynchrone Handler auf dem Host-Event-Loop, blockierende synchrone Handler in Worker-Threads. Prozessausführung muss explizit gewählt werden.
- Ermögliche eigene Provider, Resource-Lifecycles, Scopes, Executor-Implementierungen und Transportadapter über dokumentierte Erweiterungspunkte.
- Erlaube unabhängig konfigurierte Registries, injizierte Container und Prozess-/Thread-Pools mit unterschiedlichen Ownership-Regeln. Vermeide unbeabsichtigte globale Zustände.
- Unterstütze externe Prozess- oder Queue-Scheduler über abstrahierte Erweiterungspunkte, ohne einen verteilten Task-Queue-Dienst oder Netzwerkserver in den Kern zu integrieren.
- Erlaube dem Host die Konfiguration von Parallelitätsgrenzen, Timeouts, Queue-/Kapazitätsgrenzen und Fehlerrichtlinien, ohne eine bestimmte Infrastruktur aufzuzwingen.
- Bewahre kontrollierbare Cleanup-Reihenfolgen für Command, BackgroundTasks, Invocation-Scope, Container und Worker-Executor.
- Trenne Backend-Unterstützung klar von Aussagen über Plattform- und Fremdbibliothekskompatibilität. Behaupte keine Unterstützung für ungetestete Kombinationen.

Offizielle Referenzen:

- https://anyio.readthedocs.io/en/stable/basics.html
- https://anyio.readthedocs.io/en/stable/subprocesses.html
- https://docs.python.org/3/library/multiprocessing.html
- https://github.com/MagicStack/uvloop

## Phase 10: Integration in CommandRegistry

Integriere die neue Dependency Engine sauber in die bestehende CommandRegistry.

Erhalte:

- Command Registration
- Command Compilation
- Pydantic Validation
- Application Context Injection
- BackgroundTasks
- UploadFile und File
- Lifecycle Hooks
- Tracing
- MessagePack Serialization
- Bestehende Response-Hülle mit dem neuen JavaScript-kompatiblen Error-Objekt gemäß Phase 10c

Injizierte Parameter dürfen niemals durch externe Payloads ersetzt oder manipuliert werden.

Fehler der Dependency-Auflösung müssen sinnvoll in das vorhandene CommandErrorCode-System integriert werden.

Halte die Verantwortlichkeiten von Registry, Resolver, Providern und Container klar getrennt.

### Phase 10a: Native Pydantic-v1/v2-Kompatibilität

FuncInvoke muss sich in Anwendungen integrieren lassen, die Pydantic v1 oder v2 verwenden. Beide Versionen müssen ohne eine Änderung der Command-API des Entwicklers unterstützt werden.

Implementiere die Kompatibilitätsschicht zentral im bereits vorhandenen Modul `src/vegainvoke/_compat.py` oder, falls sinnvoll, in einem kleinen internen Kompatibilitätspaket.

**Verbindliche Anforderungen:**

- Erkenne die installierte Pydantic-Major-Version automatisch und verwende die jeweilige native API. Unter Pydantic v2 darf nicht pauschal auf `pydantic.v1` ausgewichen werden.
- Unterstütze native `BaseModel`-Klassen des jeweils installierten Pydantic-Majors als Handler-Parameter, verschachtelte Modelle, Rückgabewerte und Validierungsobjekte.
- Kapsle Unterschiede bei Imports, Model-Konfiguration, dynamischer Modellerzeugung, Validierung, Feld-Introspektion, Fehlerformatierung und JSON-Serialisierung.
- Vermeide verstreute Versionsabfragen in CommandRegistry oder der Dependency Engine. Letztere muss von Pydantic unabhängig bleiben.
- Erhalte bestehende öffentliche Methoden von InvokeRequest und InvokeResponse; stelle unter v1 bei Bedarf kompatible Methoden wie `model_validate()` und `model_dump()` auf FuncInvokes eigenen Modellen bereit, ohne Pydantic global zu verändern.
- Unterstütze weiterhin Pydantic-typische Datentypen, Dataclasses, Enum-Werte, Annotated-Feldmetadaten, verschachtelte Modelle und benutzerdefinierte Validatoren der installierten Version.
- Verändere fremde Pydantic-Modelle oder Validatoren nicht durch Monkey Patching.
- Halte die Kompatibilitätsschicht so klein wie möglich. Dokumentiere unvermeidbare Unterschiede der beiden Pydantic-Versionen bei anwendungseigenen Modellen.
- Gemischte v1- und v2-Modellklassen innerhalb derselben verschachtelten Modellhierarchie sind nicht vorausgesetzt; unterstütze und dokumentiere die native Modellfamilie pro installiertem Major.

Orientiere dich an diesen API-Unterschieden:

| Aufgabe | Pydantic v1 | Pydantic v2 |
|---|---|---|
| Konfiguration | innere Config-Klasse | ConfigDict |
| Modellvalidierung | parse_obj() | model_validate() |
| Modellexport | dict(), json() | model_dump(), model_dump_json() |
| Feld-Introspektion | __fields__ | model_fields |
| Aliase | alias und kontrollierte Eingabeverarbeitung | AliasChoices / validation_alias |
| JSON-Konvertierung | v1-Encoder bzw. JSON-Export | JSON-Export / pydantic-core |
| Validierungsfehler | errors() und explizite Bereinigung | errors() mit unterstützten Optionen |

Erhalte für beide Versionen die bestehende FuncInvoke-Semantik:

- Strikte Validierung der InvokeRequest-Hülle, insbesondere UInt32-Werte result_id und error_id ohne ungewollte Typkonvertierung; Legacy-Felder nach der Migrationsregel in Phase 10c.
- Ablehnung zusätzlicher und injizierter Parameter im Command-Payload.
- Unterstützung von snake_case und camelCase bei gleichzeitiger Ablehnung doppelter Alias-Angaben.
- Unterscheidung zwischen fehlenden Pflichtfeldern, Optional-Typen ohne Default und explizitem None.
- Erhalt von Feldconstraints, Default-Werten und non-DI-Annotated-Metadaten.
- Sichere, einheitliche strukturierte Validierungsfehler ohne Roh-Payloads, sensible Eingaben oder nicht JSON-serialisierbare Fehlerdetails.
- JSON-kompatible Rückgabewerte und unveränderte MessagePack-Response-Hülle mit JavaScript-kompatiblen Fehlerdaten gemäß Phase 10c.
- Ein klares Verhalten bei nicht unterstützten oder nicht serialisierbaren Rückgabewerten.

Implementiere kompatible Äquivalente für v2-spezifische Funktionen wie `JsonValue`, `AliasChoices` und strikte Feldvalidierung. Nutze unter v1 ausdrücklich die geeigneten v1-Validierungsmechanismen, statt lediglich Imports umzubenennen.

**Paketabhängigkeiten:**

- Passe pyproject.toml so an, dass Pydantic 1.10.x und der bisher unterstützte v2-Bereich akzeptiert werden; lege getestete Mindestversionen fest.
- Verwende gegebenenfalls Python-Versionsmarker, damit Pydantic v1 nur auf Python 3.10–3.13 ausgewählt werden kann und Python 3.14+ eine kompatible v2-Version erhält.
- Entferne die bisherige unbedingte direkte Abhängigkeit von pydantic-core, sofern sie durch die Kompatibilitätsschicht nicht mehr nötig ist. Falls v2-spezifischer Core-Code verbleibt, importiere ihn ausschließlich im v2-Pfad und verlasse dich auf die von Pydantic v2 installierte, dazu passende Core-Version.
- Verifiziere, dass eine echte Pydantic-v1-Umgebung FuncInvoke installieren, importieren und ausführen kann, ohne Pydantic v2 oder pydantic-core vorauszusetzen.
- Erhalte die bestehende Pydantic-v2-Funktionalität.

Offizielle Referenzen:

- https://docs.pydantic.dev/1.10/
- https://docs.pydantic.dev/latest/migration/

### Phase 10b: Type-First Developer Experience

Orientiere dich an der Developer Experience von FastAPI und dem Prinzip, dass reguläre Python-Typannotationen sowohl für den Entwickler als auch für die Laufzeit nutzbar sind. Übernimm ausschließlich die Konzepte, nicht das Framework und nicht dessen Quellcode.

**Ziel:** Entwickler sollen normale typisierte Python-Funktionen schreiben können. Aus derselben Funktionssignatur leitet FuncInvoke die Payload-Validierung, Dependency-Auflösung und Command-Metadaten ab. IDEs und statische Type Checker sollen dabei weiterhin die ursprünglichen Parameter- und Rückgabetypen erkennen.

#### Unterstützte Typannotationen

Unterstütze insbesondere:

- Primitive Typen: `str`, `int`, `float`, `bool`, `bytes` (mit dokumentierten Transport- und Dateiupload-Regeln).
- Container-Typen: `list[T]`, `tuple[T, ...]`, fest typisierte Tupel, `set[T]` und `dict[K, V]`, auch verschachtelt.
- PEP-604-Union-Typen (`int | str`, `Person | None`) sowie ihre Entsprechungen aus `typing.Union` und `typing.Optional`.
- `Any` als bewusst untypisierter Payload-Parameter oder bisheriger Fallback bei fehlender Annotation; Sicherheitsgrenzen und die JSON-Transportfähigkeit gelten weiterhin.
- Native Pydantic-Modelle der installierten Major-Version, Enums, Dataclasses, Literal-Typen und unterstützte Standardbibliothekstypen, etwa `datetime`, `date` und `UUID`.
- Konkrete Service-Klassen als Typen für explizit deklarierte Dependencies oder den konfigurierten Anwendungskontext.
- Typ-Aliase, Typvariablen und Generics, soweit sie konkret und eindeutig auflösbar sind.
- `Annotated[T, ...]` als Standardmechanismus für zusätzliche Metadaten.
- Forward References und verschobene Annotationen, sofern sie im Definitionskontext auflösbar sind.

Unterstütze Annotationen, die sich mit Pydantic und dem definierten JSON-/MessagePack-Vertrag sinnvoll abbilden lassen. Beliebige Python-Objekte, Klassenobjekte, nicht JSON-kompatible Daten und generische Service-Aliase ohne eindeutigen Registrierungsschlüssel sollen nicht automatisch als Payload oder Dependency akzeptiert werden. Melde nicht unterstützte, unaufgelöste oder mehrdeutige Deklarationen frühzeitig mit einem verständlichen Fehler.

Bei parametrierten Generics darf der Resolver nicht unbesehen `isinstance(value, list[str])` oder vergleichbare ungültige Runtime-Prüfungen ausführen. Unterscheide statische Typinformationen, Runtime-Typprüfung und registrierbare Dependency-Schlüssel.

#### Annotated und Metadaten

Trenne den eigentlichen Typ T von den zusätzlichen Metadaten, ohne die vom Entwickler deklarierte Annotation für IDEs zu verändern.

Beispiel:

```python
from typing import Annotated
from pydantic import Field

@registry.command()
async def find_users(
    service: Annotated[UserService, Depends()],
    limit: Annotated[int, Field(ge=1, le=100)] = 20,
    tags: list[str] | None = None,
) -> list[User]:
    return await service.find_users(limit=limit, tags=tags)
```

Der Editor und der Type Checker erkennen weiterhin `UserService`, `int`, `list[str] | None` und `list[User]`. Zur Laufzeit werden die Dependency-Metadaten und die Pydantic-Constraints getrennt ausgewertet.

- Verwende `get_type_hints(..., include_extras=True)`, `get_origin()`, `get_args()` und `inspect.signature()` für eine zentrale, einmalige Analyse bei Registrierung oder Kompilierung.
- Erkenne DI-Marker unabhängig von ihrer Position innerhalb von Annotated-Metadaten.
- Unterstütze benannte Dependencies über `Annotated[Service, Depends("primary")]`.
- Erhalte nicht von FuncInvoke ausgewertete Metadaten für die Validierung, sofern diese von Pydantic unterstützt werden.
- Erkenne widersprüchliche oder doppelte DI-/File-Marker und lehne sie mit verständlichen Fehlern ab.
- Die Typannotation einer Klasse allein darf nicht beliebige Services injizieren. Dependency Injection bleibt explizit über Depends oder den bereits konfigurierten Anwendungskontext.
- Unterscheide erforderliche Parameter, Default-Werte und explizite None-Werte; `T | None` allein ist kein Default.
- Nutze keine dynamische Auswertung untrusted externer Typbeschreibungen. Annotationen stammen aus vertrauenswürdigem Python-Anwendungscode.

#### Statische Typisierung der öffentlichen API

Stelle sicher, dass die öffentlichen APIs von FuncInvoke die Typinformationen der Entwickler erhalten.

- Verwende konsequent Generics, TypeVar, ParamSpec, Protocol und bei Bedarf Overloads.
- Der Command-Decorator soll die ursprüngliche Signatur und den Rückgabetyp einer dekorierten Funktion erhalten, statt diese zu `Callable[..., Any]` zu verbreitern.
- Erhalte bei `resolve(Service)` den statischen Rückgabetyp Service.
- Typisiere Provider-Ergebnisse und Registrierungsfunktionen so, dass inkompatible Registrierungen bereits durch IDEs und Type Checker erkannt werden können.
- Unterscheide statische Typprüfung von Runtime-Validierung. Type Hints allein sind keine Runtime-Validierung.
- Erhalte das `py.typed`-Markerfile und die Kompatibilität zum bestehenden Pyright-Setup.
- Verwende moderne Syntax, die tatsächlich unter Python 3.10 ausführbar ist; verwende nötige Backports aus typing_extensions statt ausschließlich neuerer Python-Syntax.
- Verwende `Any` nur dort, wo eine bewusst dynamische Grenze besteht. Vermeide pauschale Casts und Type-Ignore-Anweisungen als Ersatz für korrekte Typisierung.

#### Schema und Command-Introspektion

Erzeuge strukturierte, JSON-kompatible Command-Metadaten aus den bereits kompilierten Signaturen und den Pydantic-Modellen.

Erweitere die bestehende Introspektion additiv um:

- Payload-Felder mit Typ- und Validierungsinformationen, Pflichtfeldern, Defaults und unterstützten Aliasen
- Parameterquellen: Payload, Dependency, Application Context, BackgroundTasks oder File
- Ausführungsart und Unterstützung von asynchronen Handlern
- JSON Schema für Payloads, soweit die installierte Pydantic-Version dies unterstützt
- Deklarierte Rückgabetypen und optional ein generierbares Rückgabeschema, sofern serialisierbar
- Eine eindeutige Unterscheidung zwischen öffentlich akzeptierten Payload-Feldern und intern injizierten Parametern

Erhalte die bisherigen Felder der describe()-API. Veröffentliche interne Dependency-/Resource-Metadaten nicht ungeprüft über einen Transport. Schema-Erzeugung darf keine Provider initialisieren oder sensible Werte preisgeben.

Eine dokumentierte, versionsübergreifende Command-Schema-API ist erwünscht; ein OpenAPI-Server oder HTTP-Routing ist ausdrücklich nicht erforderlich.

Referenz für das Type-First-Konzept: FastAPI – Python Types Intro (https://fastapi.tiangolo.com/python-types/). Nutze Standard-Python-Mechanismen eigenständig.

### Phase 10c: Command Protocol und JavaScript-Error-Vertrag

Überarbeite die öffentliche Command-Protokollbenennung. Der kanonische Vertrag soll folgende Namen verwenden:

| Bisher | Neu | Bedeutung |
|---|---|---|
| cmd | method | Name der registrierten Python-Methode bzw. des Commands |
| callback | result_id | Identifikator für das erfolgreiche Ergebnis |
| error | error_id | Identifikator für die Ablehnung bzw. den Fehler |
| payload | args | Argumente für den Command |

`args` bezeichnet weiterhin die benannten, validierbaren Command-Argumente als JSON-Objekt oder null; keine automatische Einführung positionsbasierter Parameter. Behalte das optionale `options`-Feld bei.

Beispiel für einen kanonischen Request:

```json
{
  "method": "find_users",
  "result_id": 1,
  "error_id": 2,
  "args": {
    "limit": 20
  },
  "options": null
}
```

- Passe InvokeRequest, CommandRegistry.dispatch(), interne Variablennamen, öffentliche Beispiele, Type Hints, Schema-Generierung, Dokumentation und relevante Tests an.
- Verwende method, result_id, error_id und args konsistent als kanonische öffentliche Namen. Die Identifikatoren bleiben streng validierte unsigned 32-bit Integer; insbesondere bool, Strings und Floats dürfen nicht versehentlich als IDs akzeptiert werden.
- Die Argumente bleiben von Dependencies, Kontexten, Dateien und anderen internen Injections getrennt. Unbekannte oder manipulierte Parameter sind abzulehnen.
- Erhalte das bestehende Response-Envelope mit ok und data, sofern keine zwingende, dokumentierte Architekturentscheidung eine Erweiterung erfordert. Die Zuordnung zu result_id oder error_id bleibt Verantwortung des Transportadapters; verdopple die IDs nicht unnötig in der Response.
- Biete zur Migration eine explizit dokumentierte Legacy-Eingabekompatibilität für cmd, callback, error und payload an. Gib bei der regulären Serialisierung ausschließlich die neuen kanonischen Feldnamen aus.
- Lehne gleichzeitige Angabe alter und neuer Feldnamen für dasselbe Feld eindeutig ab, statt stillschweigend einen Wert zu bevorzugen. Prüfe dies unter Pydantic v1 und v2.
- Biete entsprechende öffentliche Python-Importpfade unter dem neuen Paketnamen und, soweit mit dem neuen Vertrag vereinbar, bisherige Aufrufmöglichkeiten. Dokumentiere Deprecations und notwendige Änderungen des Host-Adapters.
- Der vorherige Wunsch nach IPC-Abwärtskompatibilität darf die ausdrücklich verlangte neue kanonische Benennung nicht verhindern.

#### JavaScript-kompatibles Error-Objekt

Wenn ein registrierter Command fehlschlägt, soll die Fehlerantwort ein serialisierbares Objekt entsprechend der Form eines JavaScript Error transportieren, damit JavaScript daraus einen tatsächlichen Error erstellen und ein Promise damit ablehnen kann.

Definiere ein typisiertes Fehlerdatenmodell, beispielsweise `InvokeErrorData`, als Teil des zentralen Exception-Vertrags. Es muss unter Pydantic v1 und v2 funktionieren und folgende stabilen Eigenschaften besitzen:

- name: stabiler, JavaScript-kompatibler Error-Name, z. B. "ValidationError", "DependencyError" oder "ExecutionError".
- message: verständliche, öffentlich freigebbare englische Fehlermeldung.
- code: stabiler maschinenlesbarer FuncInvoke-Fehlercode.
- details: optionale, sichere JSON-kompatible Zusatzinformationen oder null.
- cause: optional eine begrenzte, ausdrücklich freigegebene und JSON-kompatible Beschreibung der Ursache oder ein verschachteltes Error-Datenobjekt. Rekonstruiere strukturierte Ursachen als echte JavaScript-Errors und übergib sie über die native Error-Constructor-Option.
- errors: optional eine begrenzte Liste strukturierter Error-Daten für tatsächlich mehrere unabhängige Fehler, etwa aus ExceptionGroup.
- stack: nicht Bestandteil des verpflichtenden Wire-Vertrags. Der JavaScript-Error erhält einen lokalen Stack vom JavaScript-Engine-Constructor; sichere Remote-Diagnose nur ausdrücklich freigeben, separat kennzeichnen und niemals ungefilterte Python-Tracebacks oder vertrauliche Informationen standardmäßig übermitteln.

Erhalte die bisherigen CommandErrorCode-Werte. Führe neue Werte nur additiv und dokumentiert ein, sofern eine bestehende Kategorie nicht ausreicht. Definiere die Abbildung von VegaInvokeError-Unterklassen auf JavaScript-Error-Namen und Fehlercodes zentral.

Beispiel einer erfolgreichen Response:

```json
{
  "ok": true,
  "data": {"users": []}
}
```

Beispiel einer fehlgeschlagenen Response:

```json
{
  "ok": false,
  "data": {
    "name": "ValidationError",
    "message": "Command argument validation failed.",
    "code": "VALIDATION_ERROR",
    "details": null
  }
}
```

Ein JavaScript Error ist eine JavaScript-Laufzeitinstanz und kann nicht als solche über JSON oder MessagePack gesendet werden. FuncInvoke muss daher deren strukturierte Daten liefern. Der JavaScript-Transportadapter rekonstruiert daraus einen echten Error und lehnt das passende Promise anhand von error_id ab.

#### Native ECMAScript-Error-Semantik und TypeScript

Orientiere dich an der Standardklasse Error aus ECMAScript und den bereitgestellten Referenzen MDN Error und TypeScript Error Handling. Verwende keine bloßen Strings oder Plain Objects als reguläre Promise-Rejection-Gründe.

- Erzeuge echte Error-Instanzen über `new Error(message, options)` bzw. geeignete native oder anwendungsspezifische Error-Unterklassen. `name`, `message`, `cause`, der native Prototype und `toString()` sollen wie bei regulären JavaScript-Errors funktionieren.
- Definiere eine erweiterbare, fest erlaubte Zuordnung zwischen vertrauenswürdigen FuncInvoke-Fehlerkategorien und JS-Error-Klassen. Nutze bei fachlich passenden Fällen native Typen wie TypeError oder RangeError; für Dependency-, Command-Validation-, Lifecycle- oder Execution-Fehler eigene Klassen, die von Error bzw. einer gemeinsamen InvokeError-Basis erben. Erzeuge ReferenceError, SyntaxError, URIError oder andere Built-ins nur dann, wenn der konkrete Fehler tatsächlich ihrer JS-Semantik entspricht.
- Name allein darf nicht mit einem echten Error-Typ verwechselt werden. Ein Error mit name="ValidationError" ist nur dann `instanceof ValidationError`, wenn er tatsächlich mit der entsprechenden Klasse konstruiert wurde.
- Verwende eine statische Allowlist oder explizit vom Entwickler registrierte Error-Factories. Rufe niemals dynamisch beliebige Konstruktoren anhand externer Namen via eval oder globalThis[name] auf.
- Unbekannte Fehlercodes oder -namen benötigen einen sicheren Fallback zu InvokeError oder Error. Keine unkontrollierte Prototype-Manipulation, keine Übernahme beliebiger Payload-Attribute und kein ungezieltes Object.assign von Remote-Daten.
- Klienten sollen anhand stabiler code-Werte, eigener Error-Unterklassen und strukturierter causes unterscheiden können, nicht durch Parsen von message.
- Erhalte relevante sichere Ursachen über `super(message, { cause })` bei Custom Error-Klassen. Wenn kein cause vorhanden ist, soll keine künstliche Ursache gesetzt werden. Verschachtelte Ursachen rekursiv und nur nach Runtime-Validierung rekonstruieren.
- Übersetze echte ExceptionGroup-Fehler aus Python in ein natives JavaScript AggregateError, sofern die Zielruntime es unterstützt. Rekonstruiere die einzelnen Fehler in `errors`, erhalte die Gruppierung und nutze einen dokumentierten sicheren Fallback, falls AggregateError nicht verfügbar ist.
- Begrenze Tiefe, Anzahl und Größe von causes/errors und validiere rekursive Daten, damit fehlerhafte oder bösartige Antworten keine unkontrollierte Rekursion oder Ressourcenerschöpfung auslösen.
- Nicht standardisierte Eigenschaften wie stack, Error.captureStackTrace, Error.prepareStackTrace, fileName, lineNumber und columnNumber dürfen nicht für Korrektheit oder Interoperabilität erforderlich sein. Nutze sie nur optional per Feature Detection.
- Nutze `Error.isError()` optional, sofern in der jeweiligen Runtime verfügbar, als native Fehlererkennung, insbesondere realmübergreifend. Verwende sonst eine dokumentierte Alternative wie `instanceof Error`, deren Grenzen bei Cross-Realm-Objekten zu berücksichtigen sind. Erfordere keine brandneue Browser- oder Node-Version allein dafür.
- Unterscheide JSON-/MessagePack-Serialisierung von structuredClone/postMessage. Selbst wenn eine Runtime Error-Objekte klonen kann, transportiert der FuncInvoke-Wire-Vertrag explizite Datenfelder; verlass dich nicht darauf, dass benutzerdefinierte Error-Unterklassen, Prototypes und Zusatzfelder bei jedem Klonverfahren erhalten bleiben.
- Bei TypeScript müssen catch-Variablen als unknown behandelt und vor Zugriff auf Eigenschaften über `instanceof`, Type Guards oder Assertion Functions eingegrenzt werden. Keine pauschalen any-Casts als Ersatz für Runtime-Prüfung.
- Definiere TypeScript-Interfaces bzw. Typ-Aliase für das rekursive Error-Datenmodell, den Request sowie eine diskriminierte Response-Union mit ok: true und ok: false. Implementiere Type Guards für unbekannte Wire-Daten. TypeScript-Typen allein validieren keine empfangene Nachricht.
- Das Referenzbeispiel soll auch unbekannte oder fehlerhaft formatierte Fehlerantworten als echten, sicheren Error behandeln, ohne vertrauliche fremde Daten zu veröffentlichen.
- Verwende moderne JS-/TS-Targets, die Error-Subclassing und ErrorOptions zuverlässig unterstützen, oder dokumentiere eine bewusst kompatible Alternative. Ein Error.cause-Polyfill oder ein Framework soll nicht unnötig vorgeschrieben werden.
- Ein Promise<T> beschreibt in TypeScript nur den Erfolgswert; Rejections sind nicht durch einen zweiten Standardtyp für Promise typisiert. Zeige deshalb explizite Type Guards im catch-Zweig.

Beispiel für einen möglichen typisierten Referenzadapter (der konkrete Runtime-Validator und die erlaubte Error-Klassen-Zuordnung sind vollständig umzusetzen):

```typescript
type JsonValue =
  | null
  | boolean
  | number
  | string
  | JsonValue[]
  | { [key: string]: JsonValue };

interface InvokeErrorData {
  name: string;
  message: string;
  code: string;
  details: JsonValue;
  cause?: InvokeErrorData | JsonValue;
  errors?: InvokeErrorData[];
}

type InvokeResponse<T> =
  | { ok: true; data: T }
  | { ok: false; data: InvokeErrorData };

class InvokeError extends Error {
  readonly code: string;
  readonly details: JsonValue;

  constructor(data: InvokeErrorData, options?: ErrorOptions) {
    super(data.message, options);
    this.name = data.name;
    this.code = data.code;
    this.details = data.details;
  }
}

class DependencyError extends InvokeError {}
class CommandValidationError extends InvokeError {}
```

Der Referenzadapter soll erst die empfangene Response validieren, dann mittels erlaubter Error-Factories eine konkrete Error-Instanz erzeugen und anschließend exakt das zugehörige Promise abschließen. Für sichere Ursachen übergibt die Factory ErrorOptions; bei mehreren Fehlern erzeugt sie AggregateError. Die leeren Beispiel-Unterklassen sind bei tatsächlicher Implementierung sinnvoll zu dokumentieren und zu testen.

#### Promise- und Async/Await-Fehlerbehandlung

- Zeige die Verwendung von try/catch, async/await und Promise.catch() mit tatsächlichen Error-Instanzen.
- Verhindere unhandled rejections im eigenen Adapter. Starte keine unbeobachteten Tasks/Promises; Fehler dürfen nicht stillschweigend ignoriert werden.
- Versprich keine automatische Behandlung aller später vom Anwendungsentwickler ignorierten Promise-Rejections; dokumentiere, dass der Aufrufer den Fehler bewusst behandeln muss.
- Beende jedes ausstehende Promise höchstens einmal. Registriere eine sichere Paarung von result_id/error_id, entferne die zugehörigen Callback-Registrierungen bei Erfolg, Fehler, Timeout oder Abbruch und ignoriere bzw. diagnostiziere verspätete oder doppelte Responses.
- Unterscheide Command-Fehler, lokale Transport-/Protokollfehler und Transportabbrüche. Ein Fehler während der Deserialisierung darf kein Promise unaufgelöst lassen oder einen fremden Callback auslösen.
- Fehler, die am aktuellen Layer nicht zuverlässig behandelt werden können, sollen nach angemessener Diagnose erneut geworfen bzw. als Promise-Rejection weitergegeben werden. Verwende keine leeren catch-Blöcke und keine stillschweigenden Erfolgswerte als Fehlerersatz.
- Stelle geeignete dokumentierte Hooks für Fehlerbeobachtung zur Verfügung, ohne standardmäßig vollständige Error-Inhalte, Ursachen oder sensible Payloads zu loggen.
- Der JS-/TS-Referenzadapter bleibt framework- und transportunabhängig. Unterstütze Integration in Browser, WebView und serverseitige JavaScript-Runtimes. React Error Boundaries dürfen höchstens als optionales Anwendungsbeispiel dokumentiert werden; sie sind kein Ersatz für Promise-Fehlerbehandlung und keine FuncInvoke-Abhängigkeit.
- Erstelle ausführbare, kleine JavaScript-/TypeScript-Beispiele und, soweit eine passende Runtime verfügbar ist, automatisierte Tests. Erzwinge für Installation und Nutzung des Python-Kerns weder Node.js noch eine JavaScript-Toolchain.
- Dokumentiere alle neuen JS-/TS-APIs und Hilfsfunktionen auf Englisch; der 300-Zeilen-Standard soll auch für neu erstellte handgeschriebene JS-/TS-Referenzdateien gelten.

Beispiel der Aufruferseite:

```typescript
try {
  const result = await invoke<User[]>("find_users", { limit: 20 });
  console.log(result);
} catch (error: unknown) {
  if (error instanceof DependencyError) {
    console.error(error.code, error.message);
  } else if (error instanceof InvokeError) {
    console.error(error.code, error.message);
  } else if (error instanceof Error) {
    console.error(error.name, error.message);
  } else {
    throw error;
  }
}
```

Die Referenzimplementierung muss eine konkrete DependencyError-Instanz erzeugen, damit die erste Prüfung funktioniert. Verlasse dich nicht allein auf den String in name.

Referenzen:

- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError
- https://www.w3schools.com/typescript/typescript_error_handling.php

- Gib bei Command-Fehlern kein erfolgreiches Ergebnis mit eingebettetem Fehler zurück; ok muss false sein.
- Der Transportadapter muss result_id und error_id korrekt zuordnen und Promise-Handler genau einmal abschließen.
- Erwartete Fehler einer gültigen Anfrage werden als Error-Daten modelliert. Bei ungültiger Request-Hülle muss der Host-Adapter die Validierungsfehler behandeln; sind IDs nicht gültig oder nicht verfügbar, darf kein beliebiger Callback ausgelöst werden.
- Implementiere robuste Fehlerübersetzung für CommandException, Validierungsfehler, Dependencies, Provider, Ressourcen, Executor, Multiprocessing, Timeout und SerializationError.
- Sichere auch Fehlerantwort-Serialisierung gegen nicht serialisierbare Details ab. Der Error-Vertrag muss in JSON und MessagePack dieselben semantischen Feldwerte transportieren.
- Behandle Abbruchsignale weiterhin getrennt. Wenn der Host eine Promise-Ablehnung für explizite Cancellation oder einen Timeout erzeugt, muss dies über einen dokumentierten, geeigneten Fehlercode erfolgen und darf reguläre Backend-Cancellation nicht verschlucken.
- Ein Host-Adapter kann die Error-Daten zur Laufzeit mit einem eigenen JS-Error-Typ versehen. FuncInvoke selbst bleibt transportunabhängig und implementiert keinen JavaScript-Runtime- oder Netzwerkserver.
- Ergänze eine nachvollziehbare JSON-Schema- bzw. Typbeschreibung des neuen Request-, Response- und Error-Vertrags, einschließlich eines TypeScript-Typbeispiels.

## Phase 11: Introspection

Erweitere die Dependency Engine um geeignete Diagnosefunktionen.

Beispielsweise:

```python
container.describe()
container.validate()
container.traverse()
```

Ermögliche die Inspektion von:

- Registrierten Dependencies
- Provider-Typen
- Scopes
- Dependency Graph
- Initialisierungszuständen
- Aktiven Overrides
- Fehlenden Dependencies
- Zyklischen Abhängigkeiten

Gib dabei keine sensitiven Ressourceninhalte, Secrets oder internen Zugangsdaten aus.

## Phase 12: Tests

Übertrage die durch die bisherigen FuncInvoke-Tests abgedeckten Verhaltensanforderungen in eigenständig erstellte Regressionstests im neuen Projekt. Alle weiterhin gültigen Anforderungen der Referenz-Test-Suite müssen abgedeckt sein; dokumentiere bewusst geänderte Verträge, insbesondere das neue Command-Protokoll. Ändere oder lösche keine Tests im Referenz-Fork.

Erstelle zusätzliche Unit- und Integrationstests für:

- Provider-Typen
- Alle Scopes
- Synchrone und asynchrone Provider
- Rekursive Dependency Resolution
- Dependency Cycles
- Fehlende Dependencies
- Named Dependencies
- Dependency Overrides
- Verschachtelte Overrides
- Parallele Auflösung
- Concurrent Singleton Initialization
- Resource Initialization
- Resource Shutdown
- Shutdown-Reihenfolge
- Exception Handling
- Cancellation
- BackgroundTasks mit Invocation-Ressourcen
- Container Isolation
- None als gültiger Dependency-Wert
- Abwärtskompatibilität
- Schutz injizierter Parameter vor externer Manipulation

Ergänze versionsübergreifende Regressionstests für Pydantic v1 und v2:

- Installation und Import unter beiden separat installierten Major-Versionen
- Native Pydantic-Modelle als Parameter und Rückgabewerte
- Verschachtelte Modelle und benutzerdefinierte Validatoren
- Dynamische Command-Modelle und Introspektion
- Strikte InvokeRequest-Validierung sowie UInt32-Grenzwerte
- Pflichtfelder, Optional ohne Default, None und explizite Defaults
- Alias-Duplikate, zusätzliche Felder und injizierte Parameter
- Sichere, JSON-kompatible Validierungsfehler
- JSON-/MessagePack-Kompatibilität gleicher fachlicher Eingaben und Ausgaben
- Keine unbedingten v2-spezifischen Imports unter v1

Ergänze Type-First-Tests und statische Typprüfungsbeispiele:

- Primitive, verschachtelte generische Typen, Union, Optional und explizites None.
- Annotated mit kombinierten Metadaten, Pydantic Field-Constraints und DI-/File-Markern.
- Forward References, Typ-Aliase und sinnvolle Fehlermeldungen für nicht auflösbare Typen.
- Unveränderte statische Handler-Signatur nach Dekoration, korrekt typisierte Provider und resolve()-Ergebnisse (z. B. mittels assert_type aus typing_extensions).
- Schema-Erzeugung ohne Initialisierung der Provider, mit kompatiblen Aliasen und ohne interne Dependency-Felder im Payload-Schema.
- Identische dokumentierte Sicherheitsgrenzen für Payloads in Pydantic v1 und v2.

Ergänze Tests für die Ausführungsmodelle und Code-Standards:

- Native asyncio-Loop, AnyIO mit asyncio- und Trio-Backend sowie uvloop auf unterstützten Plattformen.
- Thread-Ausführung, Event-Loop-Responsiveness, ContextVar-Propagation und konfigurierbare Kapazitätsgrenzen.
- Reale getrennte Worker-Prozesse (überprüfbare Prozess-IDs) und CPU-bound-Commands.
- Multiprocessing mit spawn und unterstützten alternativen Startmethoden, getrennte Container/Singletons pro Prozess sowie Resource-Lifecycle im Worker.
- Worker-Initialisierung, nicht serialisierbare Argumente, Worker-Absturz, Cancellation und geordnetes Executor-Shutdown ohne verwaiste Prozesse.
- Parallele Invocations, mehrere unabhängige Registries, fehlerhafte Provider und Ressourcen-Cleanup in jedem unterstützten Backend.
- Angepasste Plattform- und Python-Testmatrix ohne obligatorische uvloop-Installation auf nicht unterstützten Systemen.
- Explizite Erweiterungspunkte für eigene Ausführungsstrategien und Provider.
- Zeilenlimit-Check aller handgeschriebenen Python-Dateien nach Ruff-Formatierung.
- Erhalt und Auswertung englischer Doc-Metadaten in Kombination mit Depends und Pydantic Field.

Ergänze Tests für das zentrale Exception-System:

- Sämtliche von FuncInvoke definierten fachlichen Exceptions sind Unterklassen von VegaInvokeError.
- Gezieltes Abfangen einzelner Fehlerklassen, Erweiterung durch anwendungseigene Exceptions und kompatible bisherige CommandException-API.
- Fehlerursachen, Dependency-Pfade, stabile Fehlercodes und korrekte Exception-Chaining-Semantik.
- Registrierung, Validierung, Dependency-Auflösung, Scope-Konflikte, Overrides, Lifecycle, Resource- und Executor-Fehler.
- Fehlerübersetzung in das bestehende InvokeResponse-Format unter Pydantic v1 und v2.
- Geheimnisfreie externe Fehlermeldungen, nicht serialisierbare Details und robuste Error-Mapper-Fallbacks.
- Erhalt von Cancellation und Kontrollfluss-Exceptions bei allen unterstützten Backends.
- Mehrere parallele Fehler, ExceptionGroup und Cleanup-Fehler unter Python 3.10–3.14.
- Fehler und nicht serialisierbare Fremdexceptions aus echten Worker-Prozessen, Worker-Ausfall und sichere Remote-Fehlerdarstellung.
- Fehler aus BackgroundTasks und Hooks nach dem Dispatch ohne Veränderung einer bereits gesendeten Response.

Ergänze Tests für den überarbeiteten Command- und JavaScript-Fehlervertrag:

- Kanonische method/result_id/error_id/args-Requests und entsprechende Serialisierung unter beiden Pydantic-Versionen.
- Legacy-Request-Migration und Ablehnung konkurrierender alter und neuer Feldnamen.
- Strikte ID-Validierung und Argument-Validierung, einschließlich Schutz injizierter Parameter.
- Erfolgs- und Fehlerantworten mit JavaScript-kompatiblen name/message/code/details-Feldern und JSON-/MessagePack-Roundtrips.
- Sichere Fehlermeldungen, robuste Serialisierung und Fehlerzuordnung sämtlicher relevanter Exception-Kategorien.
- Transportbeispiel mit korrekt zugeordneten result_id/error_id sowie Promise-Ablehnung durch eine tatsächliche JavaScript Error-Instanz; wenn eine JavaScript-Testumgebung verfügbar ist, teste instanceof Error und Promise.catch().
- JS-/TS-Referenzadapter: konkrete native und benutzerdefinierte Error-Unterklassen, instanceof, toString, Error.cause, rekursive Ursachen und AggregateError.errors.
- Sichere Error-Factory-Allowlist, unbekannte Fehlercodes, fehlerhafte Response-Daten, begrenzte Error-Rekursion und fehlende optionale Runtime-Funktionen.
- TypeScript strict-Mode, Catch-Variablen vom Typ unknown, Type Guards und diskriminierte Response-Union.
- Promise-Erfolg, Ablehnung, Timeout, Abbruch, Callback-Freigabe, doppelte oder verspätete Responses und keine eigenen unbehandelten Rejections.
- Vergleiche JSON- und MessagePack-Error-Daten einschließlich freigegebener Causes und aggregierter Fehler. Prüfe, dass Stacktraces und vertrauliche Remote-Details nicht automatisch übertragen werden.
- Prüfe, dass _utils.py von der Zeilenlimitprüfung korrekt ausgenommen ist, aber die übrigen Python-Dateien weiterhin maximal 300 physische Zeilen haben.

Stelle sicher, dass Tests deterministisch sind und keine unbeabsichtigten Netzwerkzugriffe benötigen.

Behebe Fehler in der Implementierung, statt Tests oder Sicherheitsanforderungen abzuschwächen.

## Phase 13: Qualitätssicherung

Führe ausschließlich im neu erstellten Projekt die folgenden Projektprüfungen aus:

```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest -v
uv run pytest --cov=vegainvoke --cov-branch --cov-report=term-missing
uv build
```

Führe zusätzlich den neu implementierten automatisierten Check für das 300-Zeilen-Limit aus. Jede handgeschriebene Python-Datei außer src/vegainvoke/_utils.py muss den Check nach der Formatierung bestehen.

Führe die Tests getrennt für native asyncio, AnyIO/asyncio, AnyIO/Trio, uvloop (wo unterstützt) und multiprocessing (spawn sowie unterstützte alternative Startmethoden) aus. Nutze eine sinnvolle CI-Matrix für die Kreuzkombinationen aus Python, Pydantic, Backend und Betriebssystem. Dokumentiere nicht verfügbare Kombinationen ausdrücklich, statt sie als bestanden auszugeben.

Erhalte das im Projekt definierte Coverage-Ziel von 95 Prozent.

Führe getrennte, reproduzierbare Testumgebungen für beide Pydantic-Majors aus. Ein Standardlauf mit uv sync allein reicht für die Verifikation beider Versionen nicht aus.

| Python | Pydantic v1 (1.10.x) | Pydantic v2 |
|---|---|---|
| 3.10 | Testen | Testen |
| 3.11 | Testen | Testen |
| 3.12 | Testen | Testen |
| 3.13 | Testen | Testen |
| 3.14 | Nicht offiziell unterstützt | Testen |

Verwende getrennte virtuelle Umgebungen oder CI-Matrix-Jobs, prüfe die tatsächlich installierte Major-Version und teste jeweils die zulässige Mindestversion sowie eine aktuelle kompatible Version. Halte die CI reproduzierbar.

Die Pydantic-v1-Dokumentation nennt Python 3.13 als letzte unterstützte Python-Version. Behaupte daher keine native v1-Kompatibilität mit Python 3.14.

Prüfe abschließend pyproject.toml, das Lockfile und den Dependency Tree, um sicherzustellen, dass FuncInvoke, Dependency Injector, FastAPI und Starlette weder direkt noch transitiv installiert werden. Führe die eigenen reproduzierbaren Performance-Benchmarks aus und dokumentiere die Ergebnisse ohne unbelegte Vergleiche.

Dokumentiere Prüfungen, die aufgrund fehlender lokaler Umgebungen nicht ausgeführt werden konnten.

## Phase 14: Dokumentation

Erstelle bzw. vervollständige ausschließlich im neuen Projekt:

- README.md
- CHANGELOG.md
- API-Dokumentation
- Beispiele
- Architektur-Dokumentation

Dokumentiere insbesondere:

- Provider-System
- Dependency Scopes
- Dependency Graph
- Resource Lifecycle
- Concurrency
- Overrides
- Named Dependencies
- Lifecycle Ownership
- Migration bestehender APIs
- Grenzen der Thread-Safety
- Pydantic-v1/v2-Support, Versionsgrenzen und Installation
- Unterschiede und Grenzen der Pydantic-Kompatibilität
- Type-First API, unterstützte Annotationen, Annotated-Marker und IDE-/Type-Checker-Beispiele
- Generierte Command-Schemas und Trennung zwischen Payload und internen Injections
- Englische API-Dokumentation mit Doc inklusive Concurrency-, Lifecycle- und Ownership-Verträgen
- Ausführungsstrategien für asyncio, AnyIO, Trio, uvloop, Threads und Multiprocessing, einschließlich Grenzen der Plattformkompatibilität
- Erweiterungspunkte und Beispiele für komplexe Mehrprozess- und Multi-Registry-Anwendungen
- Automatisierter 300-Zeilen-Check und fachliche Modulstruktur
- Zentrale Exception-Hierarchie, Fehlercodes, Python- und IPC-Fehlergrenzen, ExceptionGroup und erweiterbare Error-Mapper
- Neuer Command-Vertrag (method, result_id, error_id, args), Legacy-Migration und JavaScript-/TypeScript-Promise-Fehlerbeispiele
- Native JavaScript-Error-Semantik, Cause, AggregateError, Type Guards sowie Promise- und Callback-Lifecycle
- Dokumentierte Ausnahme für _utils.py und englische Aufgabenbeschreibung jeder funktionalen Einheit

Erstelle bei wesentlichen Architekturentscheidungen geeignete ADRs.

## Abschlusskriterien

Die Aufgabe ist erst abgeschlossen, wenn:

1. Die Dependency Engine vollständig intern implementiert ist.
2. Keine Abhängigkeit von einem der vier Referenzprojekte besteht.
3. Die neue Engine in CommandRegistry integriert ist.
4. Sinnvolle bestehende öffentliche APIs und ihre Semantik unter dem neuen Paketnamen kompatibel geblieben sind; die Import-Migration ist dokumentiert.
5. Die Implementierung durch aussagekräftige Tests abgesichert ist.
6. Die verfügbaren Qualitätsprüfungen erfolgreich abgeschlossen sind.
7. Die Dokumentation dem tatsächlichen Verhalten entspricht.
8. Keine unnötigen Abhängigkeiten oder Abstraktionen entstanden sind.
9. FuncInvoke in echten, getrennten Pydantic-v1- und Pydantic-v2-Umgebungen funktioniert; unter v1 darf pydantic-core nicht vorausgesetzt werden.
10. Die unterstützten Python-/Pydantic-Kombinationen und ihre Testergebnisse nachvollziehbar dokumentiert sind.
11. Standard-Python-Type-Hints als gemeinsame Grundlage für statische Typisierung, Validierung, explizite DI und Command-Introspektion dienen, ohne dass FastAPI zur Abhängigkeit wird.
12. Keine handgeschriebene Python-Datei außer src/vegainvoke/_utils.py länger als 300 physische Zeilen ist und ein automatisierter Check dies in CI sicherstellt.
13. Alle funktionalen Einheiten verständlich auf Englisch dokumentiert sind und die öffentliche API Doc-Metadaten über annotated_doc verwendet.
14. Native asyncio-Ausführung, AnyIO-Backends, uvloop auf geeigneten Plattformen und explizite echte Multiprocessing-Ausführung mit korrektem Lifecycle unterstützt und getestet werden.
15. Entwickler die Engine über dokumentierte, typisierte Erweiterungspunkte in komplexe nebenläufige und mehrprozessige Systeme integrieren können, ohne den Kern verändern zu müssen.
16. Alle bibliothekseigenen Fehler einer gemeinsamen Exception-Hierarchie angehören und Fehlerübersetzung, Cancellation, Cleanup, Worker-Fehler sowie bestehende Fehlercodes und Import-Pfade getestet und dokumentiert sind.
17. Der neue kanonische Command-Vertrag method/result_id/error_id/args in beiden Pydantic-Majors funktioniert und die Legacy-Migration dokumentiert ist.
18. Command-Fehler als strukturierte, JSON-/MessagePack-kompatible JavaScript-Error-Daten übermittelt werden und ein Transportadapter nachweisbar daraus echte JS-Errors zur Promise-Ablehnung erzeugen kann.
19. Der JS-/TS-Referenzadapter native und fachliche Error-Klassen, sichere Causes, AggregateError, Runtime-Type-Guards, unknown-Catch-Variablen und einen korrekten Promise-/Callback-Lifecycle unterstützt; die tatsächlich getesteten Runtimes sind dokumentiert.
20. Eine neue, eigenständige, astronomisch benannte, professionell strukturierte und installierbare Python-Bibliothek in einem neu erstellten Geschwisterordner innerhalb des übergebenen Root-Pfades entstanden ist.
21. Alle vier Referenz-Checkouts unverändert geblieben sind und ausschließlich zum Lesen, Verstehen und Vergleichen genutzt wurden. Keine Runtime-, Build- oder Entwicklungsabhängigkeit und keine Symlinks zu diesen Referenz-Checkouts bestehen.
22. Der gewählte moderne astronomisch inspirierte Name konsistent in Paket, Distribution, Ordner, Fehlerklasse, Tests und Dokumentation verwendet wird.
23. Architekturentscheidungen aus dem Vergleich aller vier Referenzen nachvollziehbar dokumentiert sind und die Effizienz der neuen Bibliothek mit reproduzierbaren eigenen Benchmarks überprüft wurde.

Arbeite iterativ und behebe gefundene Probleme eigenständig.

Bevorzuge korrekte, wartbare und kompakte Implementierungen gegenüber maximalem Funktionsumfang.

Falls eine Designentscheidung erforderlich ist, orientiere dich an der bestehenden Philosophie von FuncInvoke.

Verändere keine produktiven Systeme, veröffentliche keine Pakete und pushe oder merge keine Änderungen ohne Freigabe.

Erstelle abschließend einen technischen Bericht über:

- Implementierte Funktionen
- Architekturentscheidungen
- Absoluter Pfad und vollständige Struktur des neu erstellten Projekts
- Neu erstellte Dateien und Bestätigung des unveränderten Zustands aller vier Referenz-Checkouts
- Gewählter astronomisch inspirierter Bibliotheksname, Begründung und Migrationshinweise
- Vergleichsmatrix aller vier Referenzarchitekturen und verifizierte Performance-Benchmark-Ergebnisse
- API-Erweiterungen
- Testergebnisse
- Code Coverage
- Kompatibilität einschließlich erprobter Python-/Pydantic-Kombinationen, Async-Backends und Prozess-Startmethoden
- Ergebnis des 300-Zeilen-Checks und Übersicht über die aufgeteilten Module
- Verfügbare Ausführungsstrategien, Erweiterungspunkte und Lifecycle-Garantien
- Exception-Hierarchie, Kompatibilität bestehender Fehler-APIs und sichere Fehlerübersetzung
- Neuer Command-Protokollvertrag, Migration, JavaScript-Error-Format und Promise-Integrationsbeispiel
- Verbleibende Risiken und Einschränkungen
- Mögliche weitere Optimierungen

Das Ziel ist keine Kopie von FuncInvoke, Dependency Injector, FastAPI oder Starlette, sondern eine eigenständige, moderne, astronomisch benannte, typisierte Invocation-/Execution-Library mit eigener Dependency Engine und effizienter asynchroner, transportunabhängiger Architektur.

**Prüfe jetzt den angegebenen Windows-Root-Pfad. Analysiere die vier lokalen Referenz-Checkouts ausschließlich lesend, wähle den astronomisch inspirierten Bibliotheksnamen, erstelle den neuen Projektordner und beginne mit der eigenständigen Implementierung. Wenn der Pfad in deiner Umgebung nicht erreichbar ist, frage zuerst nach einem zugänglichen Pfad.**
