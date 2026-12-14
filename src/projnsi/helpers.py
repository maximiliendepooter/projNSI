


def get_wind_dir_from_deg(deg: int) -> str:
    num_dirs = 8

    # la distace entre chaque diretions
    sector_size =360//num_dirs # 8 est le nombre de directions possibles 

    dirs = ["N-S", "NE-SO", "E-O", "SE-NO", "S-N", "SO-NE", "O-E", "NO-SE"]

    index = round(deg / sector_size) % num_dirs

    return dirs[index]

    