# High Level Design (HLD) - Party Drink Tracking App (Mermaid Version)

## System Architecture

```mermaid
graph TB
    subgraph "Client Layer"
        GB[Guest Browser]
        HB[Host Browser]
        MD[Mobile Device]
    end
    
    subgraph "Web Server Layer"
        FA[Flask Application]
        GP[Guest Interface :4000]
        HP[Host Interface :4001]
    end
    
    subgraph "Business Logic Layer"
        BC[BAC Calculator]
        DM[Drink Manager]
        GM[Guest Manager]
        GG[Graph Generator]
    end
    
    subgraph "Data Layer"
        MS[In-Memory Storage]
        DD[Drink Database]
        GL[Guest List]
        IA[Image Assets]
    end
    
    GB --> GP
    HB --> HP
    MD --> GP
    MD --> HP
    
    GP --> FA
    HP --> FA
    
    FA --> BC
    FA --> DM
    FA --> GM
    FA --> GG
    
    BC --> MS
    DM --> DD
    GM --> GL
    GG --> MS
    GG --> IA
```

## Component Relationships

```mermaid
classDiagram
    class FlaskApp {
        -DRINKS_DATA: dict
        -GUEST_DRINKS: dict
        -GUEST_WEIGHTS: dict
        +get_local_ip(): str
        +load_guests(): list
        +load_drinks(): dict
        +calculate_bac(weight, drinks, hours): float
        +register_drink(): JSON
        +get_guest_drinks(): JSON
        +get_bac_data(): JSON
        +get_bac_graph(): JSON
        +serve_image(): File
    }
    
    class BACCalculator {
        -r: float = 0.68
        -beta: float = 0.015
        +calculate_bac(weight_lbs, drinks_consumed, hours_elapsed): float
        -convert_weight_to_grams(weight_lbs): float
        -calculate_alcohol_grams(drinks_consumed): float
    }
    
    class DrinkManager {
        +load_drinks(): dict
        +get_drink_info(drink_name): dict
        +validate_drink(drink_name): bool
    }
    
    class GuestManager {
        +load_guests(): list
        +register_guest(guest_name, weight): void
        +get_guest_weight(guest_name): float
        +update_guest_drinks(guest_name, drink_name): int
    }
    
    class GraphGenerator {
        +generate_bac_graph(): JSON
        +create_time_series_data(guests): list
        +format_plotly_data(traces, layout): JSON
    }
    
    FlaskApp --> BACCalculator
    FlaskApp --> DrinkManager
    FlaskApp --> GuestManager
    FlaskApp --> GraphGenerator
```

## Data Flow

```mermaid
flowchart LR
    GI[Guest Interface] --> FA[Flask App]
    FA --> DS[Data Storage]
    FA --> BC[BAC Calculator]
    BC --> DS
    FA --> HI[Host Interface]
    
    subgraph "Data Flow"
        DS --> BC
        BC --> FA
        FA --> GI
        FA --> HI
    end
```

## Use Case Diagram

```mermaid
graph TB
    subgraph "Party Drink Tracking System"
        UC1[Register Drink]
        UC2[View Drink History]
        UC3[Set Personal Weight]
        UC4[Monitor Party Status]
        UC5[View BAC Graph]
        UC6[Check Safety Levels]
        UC7[Access Guest Interface]
        UC8[Access Host Interface]
    end
    
    Guest[Party Guest] --> UC1
    Guest --> UC2
    Guest --> UC3
    Guest --> UC7
    
    Host[Party Host] --> UC4
    Host --> UC5
    Host --> UC6
    Host --> UC8
    
    UC1 -.-> UC2
    UC4 -.-> UC5
    UC4 -.-> UC6
```

## Sequence Diagram - Guest Registers Drink

```mermaid
sequenceDiagram
    participant G as Guest
    participant GI as Guest Interface
    participant FS as Flask Server
    participant BC as BAC Calculator
    participant DS as Data Storage
    participant DD as Drink Database
    
    G->>GI: Select name and drink
    GI->>GI: Validate selection
    GI->>FS: POST /api/register_drink
    Note over FS: {guest: "Alice Johnson", drink: "Beer", weight: 150}
    
    FS->>DS: Check guest existence
    alt Guest not found
        FS->>DS: Create guest entry
        FS->>DS: Set guest weight
    end
    
    FS->>DS: Increment drink count
    FS->>DD: Get drink specifications
    DD->>FS: Return drink data
    FS->>BC: Calculate BAC
    Note over BC: weight=150, drinks={"Beer": 2}, hours=1.5
    
    BC->>BC: Apply Widmark formula
    BC->>FS: Return BAC value
    FS->>GI: Return success response
    GI->>G: Show confirmation + count
```

## Deployment Architecture

```mermaid
graph TB
    subgraph "Party Host Machine"
        FA[Flask Application]
        DS[In-Memory Data]
        SA[Static Assets]
        CF[Configuration]
    end
    
    subgraph "Local Network"
        GD1[Guest Device 1]
        GD2[Guest Device 2]
        HD[Host Device]
    end
    
    FA --> DS
    FA --> SA
    FA --> CF
    
    GD1 --> FA
    GD2 --> FA
    HD --> FA
    
    GD1 -.->|HTTP :4000| FA
    GD2 -.->|HTTP :4000| FA
    HD -.->|HTTP :4001| FA
```

## Security Architecture

```mermaid
graph TB
    subgraph "Security Layers"
        CORS[CORS Headers]
        IV[Input Validation]
        EH[Error Handling]
        NAC[Network Access Control]
    end
    
    subgraph "Application Layer"
        FA[Flask App]
        API[API Endpoints]
        DV[Data Validation]
    end
    
    subgraph "Data Layer"
        IMS[In-Memory Storage]
        FS[File System]
    end
    
    CORS --> FA
    IV --> API
    EH --> API
    NAC --> FA
    
    FA --> DV
    API --> IMS
    API --> FS
```

## Performance Architecture

```mermaid
graph TB
    subgraph "Performance Optimizations"
        IMS[In-Memory Storage]
        EBC[Efficient BAC Calculation]
        CGD[Cached Graph Data]
        SAS[Static Asset Serving]
    end
    
    subgraph "Scalability Features"
        DPA[Dual Port Architecture]
        AU[Asynchronous Updates]
        RDS[Real-time Data Sync]
    end
    
    IMS --> EBC
    EBC --> CGD
    CGD --> SAS
    
    DPA --> AU
    AU --> RDS
```

## API Endpoints Overview

```mermaid
graph LR
    subgraph "REST API"
        EP1[GET /]
        EP2[GET /guest]
        EP3[GET /host]
        EP4[POST /api/register_drink]
        EP5[GET /api/guest_drinks]
        EP6[GET /api/bac_data]
        EP7[GET /api/bac_graph]
        EP8[GET /images/&lt;filename&gt;]
    end
    
    subgraph "Client Interfaces"
        GI[Guest Interface]
        HI[Host Interface]
    end
    
    GI --> EP2
    GI --> EP4
    GI --> EP5
    HI --> EP3
    HI --> EP6
    HI --> EP7
    GI --> EP8
    HI --> EP8
```

This Mermaid version will render natively on GitHub! 🎉
