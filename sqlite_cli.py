import sqlite3
import sys

# RUN in the terminal -> python sqlite_cli.py todos.db

def main():
    if len(sys.argv) < 2:
        print("Usage: python sqlite_cli.py <database_file>")
        return

    db_file = sys.argv[1]
    mode = 'table' # Default mode
    try:
        conn = sqlite3.connect(db_file)
        cursor = conn.cursor()
        print(f"Connected to {db_file}. Type 'exit' or 'quit' to close.")
        
        while True:
            query = input("sqlite> ")
            if query.lower() in ['exit', 'quit']:
                break
            if not query.strip():
                continue
            
            try:
                if query.strip().startswith('.'):
                    # Handle special commands like .schema or .tables
                    parts = query.strip().split()
                    cmd = parts[0].lower()
                    if cmd == '.schema':
                        cursor.execute("SELECT sql FROM sqlite_master WHERE type IN ('table', 'index') AND sql IS NOT NULL;")
                        for row in cursor.fetchall():
                            print(row[0] + ";")
                    elif cmd == '.tables':
                        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
                        for row in cursor.fetchall():
                            print(row[0])
                    elif cmd == '.mode' and len(parts) > 1:
                        requested_mode = parts[1].lower()
                        if requested_mode in ['column', 'markdown', 'box', 'table']:
                            mode = requested_mode
                            print(f"Mode set to {mode}")
                        else:
                            print(f"Supported modes: column, markdown, box, table")
                    else:
                        print(f"Unknown command or missing arguments: {query}")
                    continue

                cursor.execute(query)
                if query.strip().lower().startswith("select"):
                    rows = cursor.fetchall()
                    if not rows:
                        continue
                        
                    headers = [description[0] for description in cursor.description]
                    widths = [len(h) for h in headers]
                    for row in rows:
                        for i, val in enumerate(row):
                            widths[i] = max(widths[i], len(str(val)))
                    
                    if mode == 'column':
                        header_str = "  ".join(h.ljust(widths[i]) for i, h in enumerate(headers))
                        print(header_str)
                        print("-" * len(header_str))
                        for row in rows:
                            print("  ".join(str(val).ljust(widths[i]) for i, val in enumerate(row)))
                            
                    elif mode == 'markdown':
                        header_str = "| " + " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers)) + " |"
                        sep_str = "|-" + "-|-".join("-" * widths[i] for i in range(len(widths))) + "-|"
                        print(header_str)
                        print(sep_str)
                        for row in rows:
                            print("| " + " | ".join(str(val).ljust(widths[i]) for i, val in enumerate(row)) + " |")
                            
                    elif mode == 'box':
                        # Top border
                        print("┌─" + "─┬─".join("─" * widths[i] for i in range(len(widths))) + "─┐")
                        # Headers
                        print("│ " + " │ ".join(h.ljust(widths[i]) for i, h in enumerate(headers)) + " │")
                        # Divider
                        print("├─" + "─┼─".join("─" * widths[i] for i in range(len(widths))) + "─┤")
                        # Rows
                        for row in rows:
                            print("│ " + " │ ".join(str(val).ljust(widths[i]) for i, val in enumerate(row)) + " │")
                        # Bottom border
                        print("└─" + "─┴─".join("─" * widths[i] for i in range(len(widths))) + "─┘")

                    elif mode == 'table':
                        # Simple ASCII table
                        sep = "+-" + "-+-".join("-" * widths[i] for i in range(len(widths))) + "-+"
                        print(sep)
                        print("| " + " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers)) + " |")
                        print(sep)
                        for row in rows:
                            print("| " + " | ".join(str(val).ljust(widths[i]) for i, val in enumerate(row)) + " |")
                        print(sep)
                else:
                    conn.commit()
            except sqlite3.Error as e:
                print(f"Error: {e}")
                
        conn.close()
    except Exception as e:
        print(f"Failed to connect: {e}")

if __name__ == "__main__":
    main()
