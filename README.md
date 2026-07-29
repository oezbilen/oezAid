# oezAid

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Python](https://img.shields.io/badge/Python-3.14-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-PostGIS-4169E1.svg?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Development](https://img.shields.io/badge/status-early%20development-orange.svg)](#project-status)

**Geospatial disaster-response decision support: impact estimation and relief
resource coordination from continuous data streams.**

oezAid is an open-source platform for simulating natural disasters,
continuously evaluating incoming situational data, estimating their human and
infrastructural impact, and calculating the resources required for an effective
emergency response. It combines hazard models, population exposure,
infrastructure vulnerability, casualty estimation, resource planning, and
response coordination in a traceable, test-driven architecture built with
Python 3.14, PostgreSQL, and PostGIS.

> [!IMPORTANT]
> This project is in early development and is not suitable for operational
> emergency response. Simulation results are estimates with uncertainty and
> must never replace verified information, qualified experts, emergency
> services, or official disaster-management procedures.

## Vision

During a disaster, the situation changes continuously. Sensor readings,
weather observations, field reports, infrastructure failures, hospital
capacity, and rescue progress may all affect the current assessment.

oezAid aims to transform these changing inputs into a versioned situational
picture that can answer questions such as:

- How many people are exposed to the disaster?
- How many people are estimated to be unharmed, injured, missing, trapped,
  evacuated, rescued, or deceased?
- Which buildings and critical infrastructure are damaged or inaccessible?
- Which areas require assistance most urgently?
- What quantities of water, food, medicine, shelter, energy, clothing, tools,
  vehicles, and personnel are required?
- Which resources are available, reserved, in transit, or missing?
- How should limited resources be prioritized and coordinated?
- How could the situation evolve under different assumptions?

## Core Principles

- **Test-driven development:** Production behavior is introduced through
  failing tests, minimal implementations, and deliberate refactoring.
- **Uncertainty-aware results:** Estimates are represented using ranges,
  probability distributions, confidence levels, and their assumptions instead
  of misleadingly precise numbers.
- **Traceability:** Every simulation result can be traced to its input data,
  model version, parameters, execution time, and later corrections.
- **Separation of facts and estimates:** Confirmed observations, inferred
  values, forecasts, and simulated scenarios remain distinguishable.
- **Reproducibility:** A simulation can be repeated from the same model
  version, input snapshot, parameters, and random seed.
- **Spatial awareness:** Geographic data and spatial relationships are
  first-class parts of the domain model.
- **Modularity:** Disaster-specific models share a stable core without being
  tightly coupled to one another.
- **Human oversight:** The system supports decisions; it does not make
  autonomous life-critical decisions.
- **Security and data minimization:** Sensitive information is protected, and
  personally identifiable data is avoided unless a legitimate use case
  explicitly requires it.

## AI-Assisted Development

Artificial Intelligence is used as a development assistant throughout this
project.

AI assists with:

- software architecture discussions;
- disaster and resource model design;
- database and geospatial data design;
- security reviews;
- code generation and refactoring;
- test design;
- documentation;
- brainstorming and problem solving.

AI is a supporting development tool. All AI-assisted output is reviewed,
tested, validated, and adapted before it becomes part of the project.

AI-generated content is not treated as scientific or humanitarian evidence.
Domain models, assumptions, thresholds, and calculations must remain traceable
to authoritative sources and be independently validated.

## Reference-Model Approach

The project intends to use established humanitarian and disaster-impact
frameworks as transparent reference points:

- **Sphere-informed needs models** will guide the definition of humanitarian
  planning assumptions and minimum requirements for areas such as water,
  sanitation, food, shelter, and health.
- **PAGER-informed earthquake models** will guide the development of
  earthquake-impact estimation using shaking intensity, population exposure,
  structural vulnerability, and uncertainty.

These references will inform model design; they do not by themselves establish
official Sphere compliance, reproduce the USGS PAGER system, or imply
endorsement by their respective organizations. Every implemented model must
document its sources, interpretation, assumptions, units, version, limitations,
and validation status.

## Initial Scope

The first milestone will focus on an earthquake scenario with synthetic data.
It will model:

- geographic response sectors;
- population distribution;
- several building and occupancy types;
- hazard intensity and building damage levels;
- estimated casualties and trapped persons;
- hospitals, shelters, rescue teams, and supply depots;
- water, food, medical, shelter, energy, and rescue-equipment requirements;
- current inventory, shortages, reservations, and deliveries;
- area prioritization based on urgency and expected impact;
- repeated recalculation when new observations arrive;
- complete persistence of simulation inputs and results.

Additional disaster models may later include:

- floods;
- wildfires;
- severe storms;
- tsunamis;
- volcanic eruptions;
- droughts and heatwaves.

## Conceptual Processing Pipeline

```text
Data Sources
    -> Validation and Normalization
    -> Versioned Situational Picture
    -> Disaster Model
    -> Damage and Casualty Estimation
    -> Needs Assessment
    -> Resource Allocation and Logistics
    -> Alerts, API, and Dashboard
    -> New Observations and Recalculation
```

Potential data sources include sensors, weather services, seismic stations,
satellite or drone observations, geographic datasets, infrastructure
operators, hospitals, emergency services, and structured field reports.
Synthetic generators will be used for deterministic development and testing.

## Domain Overview

The core domain is expected to contain the following areas:

| Domain | Responsibility |
| --- | --- |
| Disasters | Events, hazard types, intensity, extent, and evolution |
| Geography | Areas, coordinates, boundaries, routes, and accessibility |
| Population | Exposure, demographics, mobility, and vulnerability |
| Buildings | Construction, occupancy, vulnerability, and damage |
| Infrastructure | Hospitals, utilities, roads, bridges, and communications |
| Casualties | Confirmed observations, estimates, uncertainty, and transitions |
| Resources | Types, units, inventories, reservations, and shortages |
| Logistics | Shipments, routes, travel time, capacity, and distribution |
| Response | Organizations, teams, missions, priorities, and assignments |
| Simulation | Scenarios, parameters, model versions, runs, and results |
| Audit | Sources, decisions, corrections, and complete change history |

Casualty categories must be clearly defined and must not be added together when
they represent different dimensions. For example, `rescued` and `evacuated`
describe response progress, while `injured`, `missing`, and `deceased`
describe a person's condition or known status.

## Resource Planning

Resource demand will be derived from affected populations, casualty severity,
infrastructure status, planning periods, applicable standards, and explicit
safety factors.

A simplified requirement may be calculated as:

```text
gross demand =
    affected population
    × consumption per person and period
    × planning duration
    × safety factor

shortage =
    gross demand
    - usable local inventory
    - confirmed arrivals within the required time
```

Every recommendation should retain:

- the affected area;
- the calculation period;
- required and available quantities;
- the calculated shortage;
- unit of measurement;
- priority and deadline;
- confidence level;
- calculation method and assumptions;
- source observations and model version.

## Proposed Technology Stack

- **Python 3.14** for domain logic, simulations, ingestion, and APIs;
- **PostgreSQL** for transactional and historical data;
- **PostGIS** for spatial data and geographic queries;
- **FastAPI** for HTTP and real-time interfaces;
- **psycopg** and optionally **SQLAlchemy 2** for database access;
- **Alembic** for schema migrations;
- **Pydantic** for validated boundary models;
- **pytest** for unit, integration, and acceptance tests;
- **Hypothesis** for property-based testing;
- **Ruff** for linting and formatting;
- **mypy** for static type checking.

The initial implementation will use a modular monolith. Messaging systems and
separate services will only be introduced when concrete scaling, isolation, or
integration requirements justify the additional complexity.

## Proposed Project Structure

```text
oezAid/
├── alembic/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
├── src/
│   └── oez_aid/
│       ├── domain/
│       │   ├── disasters/
│       │   ├── geography/
│       │   ├── population/
│       │   ├── casualties/
│       │   ├── infrastructure/
│       │   └── resources/
│       ├── simulation/
│       ├── ingestion/
│       ├── planning/
│       ├── application/
│       ├── persistence/
│       └── api/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── simulation/
│   ├── acceptance/
│   └── fixtures/
├── alembic.ini
├── docs/
├── pyproject.toml
├── LICENSE
└── README.md
```

This structure is provisional and will evolve through tested use cases rather
than being fixed prematurely.

## Test-Driven Development

Development follows the red-green-refactor cycle:

1. **Red:** Describe one observable behavior with a failing test.
2. **Green:** Implement the smallest correct change that passes the test.
3. **Refactor:** Improve the design while keeping all tests green.

The test suite will contain:

- unit tests for deterministic domain rules;
- property-based tests for invariants and broad input ranges;
- database integration tests against PostgreSQL and PostGIS;
- simulation tests using fixed clocks and random seeds;
- acceptance tests for complete user-facing scenarios;
- regression tests for every corrected defect.

Important invariants include conservation of population, non-negative resource
quantities, unit compatibility, chronological state transitions, reproducible
simulation runs, and prevention of conflicting reservations.

## Data and Model Integrity

The project will explicitly distinguish:

- raw observations;
- validated observations;
- confirmed facts;
- inferred values;
- model estimates;
- forecasts;
- simulated scenarios.

An estimate should normally include a likely value, an interval, a confidence
assessment, and its provenance. Later observations must not silently overwrite
historical results. Corrections and recalculations should create a new
versioned state.

## Roadmap

### Phase 1 — Foundation

- define terminology, boundaries, and invariants;
- initialize the Python project and development tooling;
- configure PostgreSQL and PostGIS;
- establish TDD, CI, code quality, and migration workflows;
- create the first versioned simulation-run model.

### Phase 2 — Earthquake MVP

- generate deterministic synthetic observations;
- model population exposure and building vulnerability;
- estimate damage, injuries, trapped persons, and fatalities;
- calculate essential resource requirements;
- persist and reproduce complete simulation runs.

### Phase 3 — Response Coordination

- model inventories, rescue teams, hospitals, and shelters;
- calculate shortages and response priorities;
- reserve resources transactionally;
- plan deliveries and missions using accessibility and travel time.

### Phase 4 — Continuous Updates

- ingest continuously arriving observations;
- update the versioned situational picture;
- recalculate estimates and shortages;
- expose changes through an API, alerts, and a dashboard.

### Phase 5 — Advanced Simulation

- introduce Monte Carlo simulations and sensitivity analysis;
- compare alternative response strategies;
- add further disaster-specific model modules;
- validate model behavior against documented historical datasets.

## Project Status

The project is currently in the concept and foundation stage. Its architecture,
domain model, public interfaces, and database schema are not yet stable.

No result produced by the software should be treated as an official casualty
count, emergency instruction, or operational recommendation.

## Contributing

Contributions will be welcome once the initial development workflow and
contribution guidelines are available.

Until then, proposed changes should:

- begin with a focused issue or clearly defined use case;
- include tests for new or changed behavior;
- preserve reproducibility and traceability;
- document assumptions and units;
- avoid presenting estimates as confirmed facts;
- keep commits small, cohesive, and reviewable.

## Security

Please do not report security vulnerabilities through public issues. A private
reporting process will be documented before the first public release.

Real personal, medical, or operational emergency data must not be added to the
repository, fixtures, examples, or issue reports.

## License

Copyright (C) 2026 Mehmet Özbilen

This project is free software licensed under the GNU General Public License,
version 3 or any later version (`GPL-3.0-or-later`).

See the [LICENSE](LICENSE) file for the complete license text.

## Disclaimer

oezAid is experimental software intended for research, education, planning
exercises, and software development. It is provided without warranty. It must
not be relied upon as the sole basis for emergency, medical, rescue,
evacuation, or other life-critical decisions.
