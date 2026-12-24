"""ShreeOOS Writer — LibreOffice Writer integration for the offline
transcription & proofing suite.

The package is intentionally import-light: pure business logic lives in the
modules here and can be unit-tested without LibreOffice or the ``uno`` bridge.
UNO-facing code is isolated in :mod:`shreeoos_writer.dialogs`,
:mod:`shreeoos_writer.document_ops` and :mod:`shreeoos_writer.player`.
"""

__version__ = "0.1.10"
APP_NAME = "ShreeOOS Writer"
EXTENSION_ID = "org.shreeoos.writer"
