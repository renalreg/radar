function date(x) {
    // Parse the YYYY-MM-DD part of an ISO 8601 string as UTC midnight.
    return new Date(x.slice(0, 10));
}
