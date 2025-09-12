import subprocess, json, time


def main():
    try:
        open('config.json', 'r')
    except:
        data={
    "delay": 60,
    "commands": {
        "Executables": [
            "executable",
            ".exe",
            ".AppImage"
        ],
        "Images": [
            ".png",
            ".jpg",
            ".jpeg",
            ".webp",
            ".svg"
        ],
        "Archives": [
            ".zip",
            ".rar",
            ".tar",
            ".mcaddon"
        ],
        "JARs": [
            ".jar"
        ],
        "Audio": [
            ".mp3"
        ],
        "ISOs": [
            ".iso"
        ],
        "Videos": [
            ".mp4",
            ".mkv"
        ],
        "PDFs": [
            ".pdf"
        ],
        "Models": [
            ".stl",
            ".step",
            ".iges",
            ".dxf"
        ],
        "Scripts": [
            ".json",
            ".js",
            ".html",
            ".css",
            ".java",
            ".py",
            ".cpp",
            ".sh"
        ],
        "Docs": [
            ".docx",
            ".pptx",
            ".csv",
            ".xlsx",
            ".txt"
        ],
        "Keys": [
            "pgp",
            ".asc",
            ".pub"
        ],
        "Blank": [
            "blank"
        ],
        "Misc": [
            ""
        ]
    },
    "folders": [
        "~/Downloads"
    ]
}
        with open('config.json', 'w') as f:
            json.dump(data, f, indent=4)
    while True:
        with open("config.json", "r") as f:
            read = f.read()
            config = json.loads(read)
        directories = config["folders"]
        commands = config["commands"]
        time.sleep(config["delay"])
        for i in directories:
            for fold, run in commands.items():
                subprocess.run(f"cd {i} && mkdir {fold}", shell=True)
                proc = subprocess.run(
                    f"cd {i} && file * | grep" + "".join([f" -iFe '{x}'" for x in run]),
                    capture_output=True,
                    shell=True,
                    text=True,
                )

                names = []

                for x in proc.stdout.strip().split("\n"):
                    if "directory" not in x:
                        names.append(x.split(":")[0])

                if names == [""]:
                    continue

                for j in names:
                    subprocess.run(f"cd {i} && mv '{j}' '{fold+'/'+j}'", shell=True)

            proca = subprocess.run(
                f"cd {i} && file *", shell=True, capture_output=True, text=True
            )

            names = []

            for x in proca.stdout.strip().split("\n"):
                name = x.split(":")[0]
                if name not in list(commands.keys()):
                    names.append(name)

            if "Folders" in names:
                names.remove("Folders")
            else:
                subprocess.run(f"cd {i} && mkdir Folders", shell=True)

            for j in names:
                subprocess.run(f"cd {i} && mv '{j}' '{'Folders/'+j}'", shell=True)
        time.sleep(config["delay"])


if __name__ == "__main__":
    main()
