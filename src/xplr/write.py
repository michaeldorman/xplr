def write(x, filename='tmp.txt'):
    """
    Writes input to plain text file.

    Args:
        x: The object to write.
        filename: Path to new file.

    Returns:
        None
    """
    # Concatenate list
    if isinstance(x, list) or isinstance(x, tuple):
        x = '\n'.join(x)
    # Write
    f = open(filename, 'w')
    f.write(x)
    f.close()
