"""
CIF I/O stubs. In production, use ASE or pymatgen.
"""
def write_cif(structure: dict, path: str):
    with open(path, "w") as f:
        f.write("# CIF STUB\n")
        for k,v in structure.items():
            f.write(f"# {k}: {v}\n")
