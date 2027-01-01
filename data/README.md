# Data

`build_database.py` validates `../thirukkural_dataset.json` and creates the
generated SQLite database at `thirukkural.sqlite`.

The source metadata provides no per-commentary licence or attribution. To avoid
claiming a licence that has not been verified, the exporter stores only the
canonical hierarchy and kural text. It deliberately does not publish the
translation or commentary fields into the app database until their licences and
sources are supplied and verified.
