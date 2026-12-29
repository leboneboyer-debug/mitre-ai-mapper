from .deval_queries_v2 import (
    development_queries,
    validation_queries,
)

from .test_queries import (
    test_queries,
    test_additions
)

ALL_QUERIES = (
    (development_queries)
    + (validation_queries)
    + (test_queries + test_additions)
)
