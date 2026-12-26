"""Hardcover GraphQL queries. Supply variables through request_data."""

GET_READING_DATA = """
query GetReadingData($listId: Int!) {
    me {
        user_books(where: {status_id: {_eq: 2}}) {
            book {
                id
                title
                slug
                cached_image
            }
        }
    }
    lists_by_pk(id: $listId) {
        name
        list_books {
            book { id }
        }
    }
}
"""

GET_READING_STATISTICS = """
query GetReadingStatistics($userId: Int!, $from: date!, $to: date!) {
    user_book_reads_aggregate(
        where: {
            user_book: {user_id: {_eq: $userId}}
            finished_at: {_gte: $from, _lte: $to}
        }
    ) {
        aggregate { count }
    }
}
"""
