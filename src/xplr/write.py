def write(x, filename='tmp.txt'):
    """
    Writes input to plain text file.

    Args:
        x: The object to write.
        filename: Path to new file.

    Returns:
        None
    """
    # Concatenate and convert to string
    if isinstance(x, list) or isinstance(x, tuple):
        x = [str(i) for i in x]
        x = '\n'.join(x)
    else:
        x = str(x)
    # Write
    f = open(filename, 'w')
    f.write(x)
    f.close()
