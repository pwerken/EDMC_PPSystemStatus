# PowerPlay System Status plugin for [EDMC](https://github.com/EDCD/EDMarketConnector/wiki)

PowerPlay System Status reports of the system your in.

## Installation

 1. Clone this repository *or* download and extract the
    [repository zip archive](https://github.com/pwerken/EDMC_PPSystemStatus/archive/main.zip)
    in your EDMC plugin directory.
 2. Then (re)start EDMC.

## Display examples

For a controlled system, the plugin shows the controlling power, system state,
control progress, undermining control points, and reinforcement control points:

```text
Yuri Grom, Exploited
02.5000% (-125 / +2,450)
```

For a contested system, the plugin shows its state and the progress for each
contending power:

```text
Contested
55.0000% Yuri Grom
45.0000% Aisling Duval
```

