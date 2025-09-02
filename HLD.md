# High Level Design (HLD) - Party Drink Tracking App

## Table of Contents
1. [Overview](#overview)
2. [System Architecture](#system-architecture)
3. [Component Design](#component-design)
4. [Data Models](#data-models)
5. [API Design](#api-design)
6. [Use Case Diagrams](#use-case-diagrams)
7. [Sequence Diagrams](#sequence-diagrams)
8. [Deployment Architecture](#deployment-architecture)
9. [Security Considerations](#security-considerations)
10. [Performance Considerations](#performance-considerations)

## Overview

The Party Drink Tracking App is a Flask-based web application designed to track alcoholic beverage consumption by party guests and calculate Blood Alcohol Content (BAC) in real-time using the scientifically-proven Widmark formula. The system provides two distinct interfaces: a guest interface for drink registration and a host interface for monitoring and safety analysis.

### Key Features
- **Real-time BAC Calculation**: Uses Widmark formula for accurate blood alcohol content estimation
- **Dual Interface Design**: Separate guest and host interfaces for different user roles
- **Interactive Visualization**: Plotly-powered charts showing BAC levels over time
- **Comprehensive Drink Database**: Pre-configured drink catalog with alcohol percentages and sizes
- **Network Accessibility**: Dynamic IP detection for cross-device access
- **Safety Monitoring**: Color-coded BAC levels with safety recommendations

## System Architecture

### High-Level Architecture Diagram

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF
skinparam componentStyle rectangle

package "Client Layer" {
    [Guest Browser] as Guest
    [Host Browser] as Host
    [Mobile Device] as Mobile
}

package "Web Server Layer" {
    [Flask Application] as Flask
    [Guest Interface :4000] as GuestPort
    [Host Interface :4001] as HostPort
}

package "Business Logic Layer" {
    [BAC Calculator] as BAC
    [Drink Manager] as DrinkMgr
    [Guest Manager] as GuestMgr
    [Graph Generator] as GraphGen
}

package "Data Layer" {
    [In-Memory Storage] as Memory
    [Drink Database] as DrinkDB
    [Guest List] as GuestList
    [Image Assets] as Images
}

package "External Services" {
    [Plotly.js] as Plotly
}

Guest --> GuestPort
Host --> HostPort
Mobile --> GuestPort
Mobile --> HostPort

GuestPort --> Flask
HostPort --> Flask

Flask --> BAC
Flask --> DrinkMgr
Flask --> GuestMgr
Flask --> GraphGen

BAC --> Memory
DrinkMgr --> DrinkDB
GuestMgr --> GuestList
GraphGen --> Memory
GraphGen --> Plotly

Flask --> Images

@enduml
```

## Component Design

### Class Diagram

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

class FlaskApp {
    - DRINKS_DATA: dict
    - GUEST_DRINKS: dict
    - GUEST_WEIGHTS: dict
    + get_local_ip(): str
    + load_guests(): list
    + load_drinks(): dict
    + calculate_bac(weight, drinks, hours): float
    + register_drink(): JSON
    + get_guest_drinks(): JSON
    + get_bac_data(): JSON
    + get_bac_graph(): JSON
    + serve_image(): File
}

class BACCalculator {
    - r: float = 0.68
    - beta: float = 0.015
    + calculate_bac(weight_lbs, drinks_consumed, hours_elapsed): float
    - convert_weight_to_grams(weight_lbs): float
    - calculate_alcohol_grams(drinks_consumed): float
}

class DrinkManager {
    + load_drinks(): dict
    + get_drink_info(drink_name): dict
    + validate_drink(drink_name): bool
}

class GuestManager {
    + load_guests(): list
    + register_guest(guest_name, weight): void
    + get_guest_weight(guest_name): float
    + update_guest_drinks(guest_name, drink_name): int
}

class GraphGenerator {
    + generate_bac_graph(): JSON
    + create_time_series_data(guests): list
    + format_plotly_data(traces, layout): JSON
}

class DataStorage {
    + DRINKS_DATA: dict
    + GUEST_DRINKS: dict
    + GUEST_WEIGHTS: dict
}

FlaskApp --> BACCalculator
FlaskApp --> DrinkManager
FlaskApp --> GuestManager
FlaskApp --> GraphGenerator
FlaskApp --> DataStorage

BACCalculator --> DataStorage
DrinkManager --> DataStorage
GuestManager --> DataStorage
GraphGenerator --> DataStorage

@enduml
```

## Data Models

### Data Structure Diagram

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

class Drink {
    + name: string
    + size_oz: float
    + alcohol_percent: float
    + image_file: string
}

class Guest {
    + name: string
    + weight: float
    + drinks_consumed: dict
    + total_drinks: int
}

class BACData {
    + bac: float
    + drinks: dict
    + total_drinks: int
    + weight: float
    + safety_level: string
}

class PartySession {
    + start_time: datetime
    + current_time: datetime
    + hours_elapsed: float
    + guests: list
}

Drink ||--o{ Guest : "consumed by"
Guest ||--|| BACData : "has"
PartySession ||--o{ Guest : "contains"

@enduml
```

### Data Flow Diagram

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

participant "Guest Interface" as GI
participant "Flask App" as FA
participant "BAC Calculator" as BAC
participant "Data Storage" as DS
participant "Host Interface" as HI

GI -> FA: POST /api/register_drink
FA -> DS: Update GUEST_DRINKS
FA -> BAC: Calculate BAC
BAC -> DS: Read drink data
BAC -> FA: Return BAC value
FA -> GI: Return success + count

HI -> FA: GET /api/bac_data
FA -> BAC: Calculate all BACs
BAC -> DS: Read all guest data
BAC -> FA: Return BAC data
FA -> HI: Return JSON data

HI -> FA: GET /api/bac_graph
FA -> BAC: Generate time series
BAC -> DS: Read historical data
BAC -> FA: Return graph data
FA -> HI: Return Plotly JSON

@enduml
```

## API Design

### REST API Endpoints

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| GET | `/` | Root redirect | - | Redirect to `/guest` |
| GET | `/guest` | Guest interface | - | HTML page |
| GET | `/host` | Host interface | - | HTML page |
| POST | `/api/register_drink` | Register drink | `{guest, drink, weight?}` | `{success, count}` |
| GET | `/api/guest_drinks` | Get all guest drinks | - | `{guest: {drink: count}}` |
| GET | `/api/bac_data` | Get BAC calculations | - | `{guest: {bac, drinks, total_drinks, weight}}` |
| GET | `/api/bac_graph` | Get graph data | - | Plotly JSON |
| GET | `/images/<filename>` | Serve drink images | - | Image file |

### API Sequence Diagram

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

participant "Guest Browser" as GB
participant "Flask Server" as FS
participant "BAC Calculator" as BC
participant "Data Storage" as DS

== Drink Registration Flow ==
GB -> FS: POST /api/register_drink
note right: {guest: "Alice", drink: "Beer", weight: 150}
FS -> DS: Check if guest exists
alt Guest doesn't exist
    FS -> DS: Create new guest entry
end
FS -> DS: Increment drink count
FS -> BC: Calculate current BAC
BC -> DS: Read drink specifications
BC -> BC: Apply Widmark formula
BC -> FS: Return BAC value
FS -> GB: Return success + count
note right: {success: true, count: 3}

== Data Retrieval Flow ==
GB -> FS: GET /api/bac_data
FS -> DS: Read all guest data
FS -> BC: Calculate BAC for each guest
BC -> DS: Read drink data for each guest
BC -> FS: Return BAC calculations
FS -> GB: Return JSON data
note right: {Alice: {bac: 0.045, drinks: {...}, total_drinks: 3, weight: 150}}

@enduml
```

## Use Case Diagrams

### Guest Use Cases

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

actor "Party Guest" as Guest
actor "Party Host" as Host

rectangle "Party Drink Tracking System" {
    usecase "Register Drink" as UC1
    usecase "View Drink History" as UC2
    usecase "Set Personal Weight" as UC3
    usecase "Monitor Party Status" as UC4
    usecase "View BAC Graph" as UC5
    usecase "Check Safety Levels" as UC6
    usecase "Access Guest Interface" as UC7
    usecase "Access Host Interface" as UC8
}

Guest --> UC1
Guest --> UC2
Guest --> UC3
Guest --> UC7

Host --> UC4
Host --> UC5
Host --> UC6
Host --> UC8

UC1 ..> UC2 : includes
UC4 ..> UC5 : includes
UC4 ..> UC6 : includes

@enduml
```

## Sequence Diagrams

### Typical Use Case: Guest Registers a Drink

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

participant "Guest" as G
participant "Guest Interface" as GI
participant "Flask Server" as FS
participant "BAC Calculator" as BC
participant "Data Storage" as DS
participant "Drink Database" as DD

G -> GI: Select name and drink
GI -> GI: Validate selection
GI -> FS: POST /api/register_drink
note right: {guest: "Alice Johnson", drink: "Beer", weight: 150}

FS -> DS: Check guest existence
alt Guest not found
    FS -> DS: Create guest entry
    FS -> DS: Set guest weight
end

FS -> DS: Increment drink count
FS -> DD: Get drink specifications
DD -> FS: Return drink data
FS -> BC: Calculate BAC
note right: weight=150, drinks={"Beer": 2}, hours=1.5

BC -> BC: Apply Widmark formula
BC -> FS: Return BAC value
FS -> GI: Return success response
GI -> G: Show confirmation + count

@enduml
```

### Typical Use Case: Host Monitors Party Status

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

participant "Host" as H
participant "Host Interface" as HI
participant "Flask Server" as FS
participant "BAC Calculator" as BC
participant "Data Storage" as DS
participant "Graph Generator" as GG

H -> HI: Access host dashboard
HI -> FS: GET /api/bac_data
FS -> DS: Read all guest data
FS -> BC: Calculate BAC for each guest

loop For each guest
    BC -> BC: Apply Widmark formula
    BC -> BC: Determine safety level
end

BC -> FS: Return BAC data
FS -> HI: Return JSON response
HI -> H: Display guest status

H -> HI: Request graph view
HI -> FS: GET /api/bac_graph
FS -> GG: Generate time series data
GG -> DS: Read historical data
GG -> GG: Create Plotly traces
GG -> FS: Return graph JSON
FS -> HI: Return Plotly data
HI -> H: Display interactive graph

@enduml
```

### Typical Use Case: Cross-Device Access

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

participant "Mobile Device" as MD
participant "Network" as N
participant "Flask Server" as FS
participant "IP Detector" as IP

MD -> N: Connect to party network
N -> FS: HTTP request to IP:4000/guest
FS -> IP: Detect local IP address
IP -> FS: Return IP (e.g., 10.0.0.186)
FS -> FS: Generate dynamic URLs
FS -> MD: Serve guest interface
note right: Links use dynamic IP instead of localhost

MD -> FS: POST /api/register_drink
FS -> FS: Process drink registration
FS -> MD: Return success response

@enduml
```

## Deployment Architecture

### Deployment Diagram

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

node "Party Host Machine" {
    component "Flask Application" as Flask
    database "In-Memory Data" as Data
    folder "Static Assets" as Assets {
        [Drink Images]
        [HTML Templates]
        [CSS/JS Files]
    }
    file "Configuration" as Config {
        [guest-list]
        [drink-list.csv]
        [requirements.txt]
    }
}

cloud "Local Network" {
    node "Guest Device 1" as GD1
    node "Guest Device 2" as GD2
    node "Host Device" as HD
}

Flask --> Data
Flask --> Assets
Flask --> Config

GD1 --> Flask : HTTP :4000
GD2 --> Flask : HTTP :4000
HD --> Flask : HTTP :4001

@enduml
```

## Security Considerations

### Security Architecture

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

package "Security Layers" {
    [CORS Headers] as CORS
    [Input Validation] as IV
    [Error Handling] as EH
    [Network Access Control] as NAC
}

package "Application Layer" {
    [Flask App] as FA
    [API Endpoints] as API
    [Data Validation] as DV
}

package "Data Layer" {
    [In-Memory Storage] as IMS
    [File System] as FS
}

CORS --> FA
IV --> API
EH --> API
NAC --> FA

FA --> DV
API --> IMS
API --> FS

@enduml
```

### Security Measures
- **CORS Configuration**: Enables cross-origin requests for network access
- **Input Validation**: Validates all API inputs to prevent injection attacks
- **Error Handling**: Graceful error handling without exposing sensitive information
- **Network Access**: Controlled access through specific ports (4000, 4001)
- **Data Sanitization**: All user inputs are sanitized before processing

## Performance Considerations

### Performance Architecture

```plantuml
@startuml
!theme plain
skinparam backgroundColor #FFFFFF

package "Performance Optimizations" {
    [In-Memory Storage] as IMS
    [Efficient BAC Calculation] as EBC
    [Cached Graph Data] as CGD
    [Static Asset Serving] as SAS
}

package "Scalability Features" {
    [Dual Port Architecture] as DPA
    [Asynchronous Updates] as AU
    [Real-time Data Sync] as RDS
}

IMS --> EBC
EBC --> CGD
CGD --> SAS

DPA --> AU
AU --> RDS

@enduml
```

### Performance Features
- **In-Memory Storage**: Fast data access without database overhead
- **Efficient Algorithms**: Optimized BAC calculation using Widmark formula
- **Cached Responses**: Graph data cached to reduce computation
- **Static Asset Optimization**: Efficient serving of images and templates
- **Dual Port Architecture**: Separates guest and host traffic for better performance
- **Real-time Updates**: 30-second auto-refresh for live monitoring

## Technology Stack

### Frontend Technologies
- **HTML5**: Semantic markup for interfaces
- **CSS3**: Modern styling with gradients and animations
- **JavaScript**: Client-side interactivity and API calls
- **Plotly.js**: Interactive data visualization

### Backend Technologies
- **Python 3.12**: Core programming language
- **Flask**: Lightweight web framework
- **Flask-CORS**: Cross-origin resource sharing
- **Pandas**: Data manipulation and analysis
- **Plotly**: Server-side graph generation

### Data Storage
- **In-Memory Dictionaries**: Primary data storage
- **CSV Files**: Drink database and guest list
- **File System**: Static assets and images

### Development Tools
- **Virtual Environment**: Isolated Python environment
- **Git**: Version control
- **Bash Scripts**: Automated deployment
- **Testing Framework**: Comprehensive test suite

## Conclusion

The Party Drink Tracking App is designed as a lightweight, real-time system for monitoring alcohol consumption at social gatherings. The architecture emphasizes simplicity, performance, and network accessibility while maintaining scientific accuracy in BAC calculations. The dual-interface design provides appropriate functionality for both guests and hosts, with real-time monitoring capabilities and safety-focused features.

The system's modular design allows for easy extension and maintenance, while the in-memory storage approach ensures fast response times for typical party scenarios. The network accessibility features make it suitable for multi-device environments commonly found at social gatherings.
