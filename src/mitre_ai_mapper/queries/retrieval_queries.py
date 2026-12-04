from .deval_queries import (
    development_queries,
    dev_additions,
    validation_queries,
    validation_additions
)

from .test_queries import (
    test_queries,
    test_additions
)

ALL_QUERIES = (
    (development_queries + dev_additions)
    + (validation_queries + validation_additions)
    + (test_queries + test_additions)
)
