def parse_target_path(target_namespace: str, separator: str = ";", format_with: str = ".") -> str:
    """
    Parses a target path that is separated by a specific character (e.g., ';')
    and formats it using the desired database-specific separator (e.g., '.').
    
    Example:
        parse_target_path("public;users") -> "public.users"
        parse_target_path("my_db") -> "my_db"
    """
    if not target_namespace:
        return ""
    
    parts = target_namespace.split(separator)
    # Remove empty parts that might occur from trailing/leading separators
    parts = [p.strip() for p in parts if p.strip()]
    
    return format_with.join(parts)
