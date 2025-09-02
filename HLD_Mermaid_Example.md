# PlantUML vs Mermaid Example

## PlantUML Version (Original)
```plantuml
@startuml
participant "Guest Browser" as GB
participant "Flask Server" as FS
participant "BAC Calculator" as BC
participant "Data Storage" as DS

GB -> FS: POST /api/register_drink
FS -> DS: Check if guest exists
FS -> DS: Increment drink count
FS -> BC: Calculate current BAC
BC -> DS: Read drink specifications
BC -> FS: Return BAC value
FS -> GB: Return success + count
@enduml
```

## Mermaid Version (GitHub Compatible)
```mermaid
sequenceDiagram
    participant GB as Guest Browser
    participant FS as Flask Server
    participant BC as BAC Calculator
    participant DS as Data Storage

    GB->>FS: POST /api/register_drink
    FS->>DS: Check if guest exists
    FS->>DS: Increment drink count
    FS->>BC: Calculate current BAC
    BC->>DS: Read drink specifications
    BC->>FS: Return BAC value
    FS->>GB: Return success + count
```

## GitHub Mermaid Support
GitHub automatically renders Mermaid diagrams in markdown files!
