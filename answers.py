# File Read & Write Challenge

def file_read_write(input_file, output_file):
    try:
        with open(input_file, 'r') as f:
            content = f.read()
        
        # Modify content (example: convert to uppercase)
        modified_content = content.upper()
        
        with open(output_file, 'w') as f:
            f.write(modified_content)
        
        print(f" Modified content written to {output_file}")
    
    except FileNotFoundError:
        print(" The input file was not found.")
    except Exception as e:
        print(f" An error occurred: {e}")


# Example usage
file_read_write("input.txt", "output.txt")
