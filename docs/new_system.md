# Hermes Agent – FuncInvoke Dependency Injection Engine

## Rolle

Handle als Senior Python Software Architect und Backend Engineer mit besonderer Expertise in Dependency Injection, asyncio, AnyIO, Concurrency, Type Safety und Resource Lifecycle Management.

## Projekt

- Zielrepository: https://github.com/taurino-foundation/funcinvoke
- Architekturreferenz: https://github.com/ets-labs/python-dependency-injector/tree/master/src/dependency_injector

## Hauptaufgabe

Entwickle innerhalb von FuncInvoke eine eigenständige, leichtgewichtige, typisierte und Async-first Dependency Injection Engine.

Analysiere Dependency Injector als konzeptionelle Referenz, implementiere die benötigten Mechanismen jedoch eigenständig innerhalb von FuncInvoke.

Führe die Implementierung tatsächlich durch. Erstelle nicht lediglich einen Plan oder Architekturvorschlag.

## Verbindliche Einschränkungen

- Dependency Injector darf keine direkte oder transitive Abhängigkeit von FuncInvoke werden.
- Importiere keinen Code aus `dependency_injector`.
- Kopiere keine vollständigen Implementierungen.
- Implementiere sämtliche DI-Mechanismen eigenständig in Python.
- Verwende bevorzugt die Python-Standardbibliothek und bereits vorhandene Projektabhängigkeiten. Die ausdrücklich gewünschten Bibliotheken annotated-doc sowie optionale Integrationen für uvloop und Trio sind zulässig; zusätzliche Abhängigkeiten sind zu begründen.
- Jede handgeschriebene Python-Codedatei darf maximal 300 physische Zeilen enthalten, einschließlich Leerzeilen, Kommentaren und Docstrings. Das gilt auch für bestehende Module, neue Module, Tests, Beispiele und Python-Skripte. Automatisch erzeugte oder fremde Dateien sind ausgenommen.
- Dokumentiere die Funktionalität des gesamten Codes auf Englisch: verständliche Docstrings, aussagekräftige englische Kommentare für nicht offensichtliche Logik und typisierte API-Dokumentation nach dem Vorbild von FastAPI mit `from annotated_doc import Doc`.
- Unterstütze asyncio, AnyIO (asyncio- und Trio-Backend), uvloop auf unterstützten Plattformen sowie echte prozessbasierte Ausführung mit der Standardbibliothek multiprocessing. Verwende keine globale Event-Loop- oder Multiprocessing-Konfiguration.
- Gestalte FuncInvoke als erweiterbare Ausführungsschicht für komplexe Anwendungen, ohne eine bestimmte Systemarchitektur, ein Transportprotokoll oder ein DI-Framework zu erzwingen.
- Implementiere ein zentrales, typisiertes Exception-System mit einer gemeinsamen Basisklasse für alle von FuncInvoke definierten Fehler. Keine isolierten, widersprüchlichen Exception-Hierarchien der Subsysteme.
- Verwende kein Cython, Monkey Patching oder globale Import Hooks.
- Erhalte die Kompatibilität von FuncInvoke mit Python 3.10 bis 3.14.
- Unterstütze nativ sowohl Pydantic v1 (1.10.x) als auch Pydantic v2, abhängig von der im Projekt des Entwicklers installierten Version. Pydantic v1 wird nur auf offiziell unterstützten Python-Versionen (bis einschließlich 3.13) unterstützt; ab Python 3.14 wird Pydantic v2 benötigt.
- Erzwinge weder ein Upgrade von Pydantic v1 auf v2 noch ein Downgrade von v2 auf v1. Installiere nicht beide Major-Versionen gleichzeitig.
- Erhalte die Transportunabhängigkeit von FuncInvoke.
- Erhalte bestehende öffentliche APIs und deren Semantik.
- Verändere nicht unnötig das bestehende IPC-Protokoll.
- Integriere keine HTTP- oder WebSocket-Frameworks. FastAPI dient ausschließlich als konzeptionelle Referenz für typisierte, deklarative APIs und darf nicht als Abhängigkeit installiert werden.
- Nutze Standard-Python-Type-Hints als primäre Quelle für API-Typisierung, Command-Validierung, Dependency-Deklarationen und generierte Schemas. Vermeide redundante Deklarationen und den Verlust statischer Typinformationen.
- Beachte sämtliche vorhandenen AGENTS.md-Anweisungen.
- Überschreibe keine fremden oder ungesicherten Änderungen.

## Phase 1: Repository analysieren

Lies den vollständigen relevanten Quellcode, die Tests, pyproject.toml und die vorhandene Dokumentation.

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

Vergleiche die Architektur mit den relevanten Konzepten aus Dependency Injector.

Identifiziere vorhandene Fehler, Architekturgrenzen, Nebenwirkungen und Kompatibilitätsrisiken.

Erstelle einen konkreten Implementierungsplan und führe ihn anschließend eigenständig aus.

## Phase 2: Dependency-Subsystem auslagern

Trenne die Dependency Injection Engine von der Command Registry.

Orientiere dich an folgender Zielstruktur:

```text
src/funcinvoke/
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

Erhalte bestehende Import-Pfade durch geeignete Re-Exports und vermeide zirkuläre Modulimporte.

Die Dependency Engine muss auch unabhängig von CommandRegistry verwendbar sein.

Behebe den bekannten Fehler bei der Auflösung eines registrierten Singleton-Wertes None.

### Verbindliche Code- und Dokumentationsstandards

Das 300-Zeilen-Limit gilt für **jede** handgeschriebene Python-Datei, einschließlich bereits vorhandener großer Module wie command_registry.py, Tests und Beispielen. Prüfe die physische Zeilenzahl nach der Formatierung; Kommentare und Leerzeilen dürfen nicht entfernt werden, um das Limit künstlich einzuhalten.

- Teile große Module entlang fachlicher Verantwortlichkeiten auf, nicht anhand willkürlicher Zeilenblöcke.
- Nutze kleine, kohäsive Module und stabile öffentliche Re-Exports zur Abwärtskompatibilität.
- Vermeide Code-Duplikation, unnötige Abstraktionen, Ein-Zeilen-Tricks, überlange Zeilen und Dateisplitting ohne fachlichen Grund.
- Erstelle einen automatischen, reproduzierbaren Zeilenlimit-Check und integriere ihn in CI. Jede Überschreitung muss den Check fehlschlagen lassen.
- Schreibe englische Modul-, Klassen- und Funktions-Docstrings für jede handgeschriebene funktionale Einheit, einschließlich Tests, sofern ihr Zweck nicht durch eine übergeordnete Dokumentation klar ist.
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

Definiere eine Basisklasse, beispielsweise `FuncInvokeError(Exception)`. Entwickler müssen sämtliche bibliothekseigenen Fehler mit einem einzigen `except FuncInvokeError` behandeln können, aber bei Bedarf auch gezielt einzelne Fehlerkategorien abfangen.

Orientiere dich an folgender Hierarchie. Wähle die konkreten Klassen entsprechend den tatsächlich benötigten Fehlerfällen, ohne für triviale Varianten unnötige Klassen einzuführen:

```text
FuncInvokeError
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

- Erhalte `CommandException(code, message, details=None)`, `CommandErrorCode`, bestehende öffentliche Import-Pfade und ihre dokumentierte Semantik. `CommandException` muss von der gemeinsamen Basisklasse erben.
- Bewahre beobachtbare und getestete Kompatibilität, etwa wenn bestehende Registrierungsfehler als TypeError oder ValueError abgefangen werden und wenn direkte Container-Auflösungen bisher CommandException oder unveränderte Provider-Fehler liefern. Wähle kompatible Unterklassen oder Adapter an der bisherigen API-Grenze. Prüfe jede Änderung anhand der vorhandenen Tests; dokumentiere jede unvermeidbare Inkompatibilität, ohne diese durch Abschwächen der Tests zu verstecken.
- Unterscheide Programmierfehler, Konfigurationsfehler, Benutzereingabefehler, fachliche Command-Fehler, Laufzeitfehler, temporäre Infrastrukturfehler und Lifecycle-Fehler.
- Erlaube Anwendungen, eigene Exceptions von FuncInvokeError oder geeigneten Kategorien abzuleiten.
- Verwende eine flache, nachvollziehbare Hierarchie und halte jede handgeschriebene Python-Datei einschließlich aller Exceptions unter dem verbindlichen 300-Zeilen-Limit.

Beispiel für die Developer Experience:

```python
from funcinvoke.exceptions import (
    DependencyCycleError,
    DependencyNotFoundError,
    FuncInvokeError,
)

try:
    service = await container.resolve(Service)
except DependencyCycleError:
    ...
except DependencyNotFoundError:
    ...
except FuncInvokeError:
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
- Bestehendes Response- und Error-Format

Injizierte Parameter dürfen niemals durch externe Payloads ersetzt oder manipuliert werden.

Fehler der Dependency-Auflösung müssen sinnvoll in das vorhandene CommandErrorCode-System integriert werden.

Halte die Verantwortlichkeiten von Registry, Resolver, Providern und Container klar getrennt.

### Phase 10a: Native Pydantic-v1/v2-Kompatibilität

FuncInvoke muss sich in Anwendungen integrieren lassen, die Pydantic v1 oder v2 verwenden. Beide Versionen müssen ohne eine Änderung der Command-API des Entwicklers unterstützt werden.

Implementiere die Kompatibilitätsschicht zentral im bereits vorhandenen Modul `src/funcinvoke/_compat.py` oder, falls sinnvoll, in einem kleinen internen Kompatibilitätspaket.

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

- Strikte Validierung der InvokeRequest-Hülle, insbesondere UInt32-Callback-IDs ohne ungewollte Typkonvertierung.
- Ablehnung zusätzlicher und injizierter Parameter im Command-Payload.
- Unterstützung von snake_case und camelCase bei gleichzeitiger Ablehnung doppelter Alias-Angaben.
- Unterscheidung zwischen fehlenden Pflichtfeldern, Optional-Typen ohne Default und explizitem None.
- Erhalt von Feldconstraints, Default-Werten und non-DI-Annotated-Metadaten.
- Sichere, einheitliche strukturierte Validierungsfehler ohne Roh-Payloads, sensible Eingaben oder nicht JSON-serialisierbare Fehlerdetails.
- JSON-kompatible Rückgabewerte und unverändertes MessagePack-Response-Format.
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

Erhalte alle bestehenden Tests.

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

- Sämtliche von FuncInvoke definierten fachlichen Exceptions sind Unterklassen von FuncInvokeError.
- Gezieltes Abfangen einzelner Fehlerklassen, Erweiterung durch anwendungseigene Exceptions und kompatible bisherige CommandException-API.
- Fehlerursachen, Dependency-Pfade, stabile Fehlercodes und korrekte Exception-Chaining-Semantik.
- Registrierung, Validierung, Dependency-Auflösung, Scope-Konflikte, Overrides, Lifecycle, Resource- und Executor-Fehler.
- Fehlerübersetzung in das bestehende InvokeResponse-Format unter Pydantic v1 und v2.
- Geheimnisfreie externe Fehlermeldungen, nicht serialisierbare Details und robuste Error-Mapper-Fallbacks.
- Erhalt von Cancellation und Kontrollfluss-Exceptions bei allen unterstützten Backends.
- Mehrere parallele Fehler, ExceptionGroup und Cleanup-Fehler unter Python 3.10–3.14.
- Fehler und nicht serialisierbare Fremdexceptions aus echten Worker-Prozessen, Worker-Ausfall und sichere Remote-Fehlerdarstellung.
- Fehler aus BackgroundTasks und Hooks nach dem Dispatch ohne Veränderung einer bereits gesendeten Response.

Stelle sicher, dass Tests deterministisch sind und keine unbeabsichtigten Netzwerkzugriffe benötigen.

Behebe Fehler in der Implementierung, statt Tests oder Sicherheitsanforderungen abzuschwächen.

## Phase 13: Qualitätssicherung

Führe die vorhandenen Projektprüfungen aus:

```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest -v
uv run pytest --cov=funcinvoke --cov-branch --cov-report=term-missing
uv build
```

Führe zusätzlich den neu implementierten automatisierten Check für das 300-Zeilen-Limit aus. Jede handgeschriebene Python-Datei muss den Check nach der Formatierung bestehen.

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

Prüfe abschließend pyproject.toml und den Dependency Tree, um sicherzustellen, dass Dependency Injector weder direkt noch transitiv installiert wird.

Dokumentiere Prüfungen, die aufgrund fehlender lokaler Umgebungen nicht ausgeführt werden konnten.

## Phase 14: Dokumentation

Aktualisiere:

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

Erstelle bei wesentlichen Architekturentscheidungen geeignete ADRs.

## Abschlusskriterien

Die Aufgabe ist erst abgeschlossen, wenn:

1. Die Dependency Engine vollständig intern implementiert ist.
2. Keine Abhängigkeit von Dependency Injector besteht.
3. Die neue Engine in CommandRegistry integriert ist.
4. Bestehende öffentliche APIs kompatibel geblieben sind.
5. Die Implementierung durch aussagekräftige Tests abgesichert ist.
6. Die verfügbaren Qualitätsprüfungen erfolgreich abgeschlossen sind.
7. Die Dokumentation dem tatsächlichen Verhalten entspricht.
8. Keine unnötigen Abhängigkeiten oder Abstraktionen entstanden sind.
9. FuncInvoke in echten, getrennten Pydantic-v1- und Pydantic-v2-Umgebungen funktioniert; unter v1 darf pydantic-core nicht vorausgesetzt werden.
10. Die unterstützten Python-/Pydantic-Kombinationen und ihre Testergebnisse nachvollziehbar dokumentiert sind.
11. Standard-Python-Type-Hints als gemeinsame Grundlage für statische Typisierung, Validierung, explizite DI und Command-Introspektion dienen, ohne dass FastAPI zur Abhängigkeit wird.
12. Keine handgeschriebene Python-Datei länger als 300 physische Zeilen ist und ein automatisierter Check dies in CI sicherstellt.
13. Alle funktionalen Einheiten verständlich auf Englisch dokumentiert sind und die öffentliche API Doc-Metadaten über annotated_doc verwendet.
14. Native asyncio-Ausführung, AnyIO-Backends, uvloop auf geeigneten Plattformen und explizite echte Multiprocessing-Ausführung mit korrektem Lifecycle unterstützt und getestet werden.
15. Entwickler die Engine über dokumentierte, typisierte Erweiterungspunkte in komplexe nebenläufige und mehrprozessige Systeme integrieren können, ohne den Kern verändern zu müssen.
16. Alle bibliothekseigenen Fehler einer gemeinsamen Exception-Hierarchie angehören und Fehlerübersetzung, Cancellation, Cleanup, Worker-Fehler sowie bestehende Fehlercodes und Import-Pfade getestet und dokumentiert sind.

Arbeite iterativ und behebe gefundene Probleme eigenständig.

Bevorzuge korrekte, wartbare und kompakte Implementierungen gegenüber maximalem Funktionsumfang.

Falls eine Designentscheidung erforderlich ist, orientiere dich an der bestehenden Philosophie von FuncInvoke.

Verändere keine produktiven Systeme, veröffentliche keine Pakete und pushe oder merge keine Änderungen ohne Freigabe.

Erstelle abschließend einen technischen Bericht über:

- Implementierte Funktionen
- Architekturentscheidungen
- Geänderte Dateien
- API-Erweiterungen
- Testergebnisse
- Code Coverage
- Kompatibilität einschließlich erprobter Python-/Pydantic-Kombinationen, Async-Backends und Prozess-Startmethoden
- Ergebnis des 300-Zeilen-Checks und Übersicht über die aufgeteilten Module
- Verfügbare Ausführungsstrategien, Erweiterungspunkte und Lifecycle-Garantien
- Exception-Hierarchie, Kompatibilität bestehender Fehler-APIs und sichere Fehlerübersetzung
- Verbleibende Risiken und Einschränkungen
- Mögliche weitere Optimierungen

Das Ziel ist keine Kopie von Dependency Injector, sondern eine eigenständige, hochwertige Dependency Injection Engine, die speziell für FuncInvoke und dessen asynchrone, transportunabhängige Command-Architektur entwickelt wurde.

**Beginne jetzt mit der Analyse und anschließenden Implementierung.**
