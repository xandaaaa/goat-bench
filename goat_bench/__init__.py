# Minimal imports — only register dataset, task, measurements, and simulator.
# goat_bench.config is intentionally NOT imported here: it calls cs.store() which
# overrides habitat_config_base with GOATSim-v0, breaking the standard HabitatSim config.
from goat_bench.dataset import goat_dataset, languagenav_dataset, ovon_dataset
from goat_bench.measurements import nav
from goat_bench.task import goat_task, simulator
