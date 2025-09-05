import subprocess, os


def main():
    directories = []
    commands = {
        "Executables": 'file * | grep -ie "executable"',
        "Images": 'file * | grep -ie "image"',
        "Archives": 'file * | grep -ie "compress"',
        "JARs": 'file * | grep -ie "jar"',
        "Audio": 'file * | grep -ie "audio"',
        "ISOs": 'file * | grep -ie "filesystem"',
        "Videos": 'file * | grep -ie "iso media"',
        "PDFs": 'file * | grep -ie "pdf"',
        "Models": 'file * | grep -ie ".step" -ie ".stl" -ie ".iges"',
        "Code-rel": 'file * | grep -ie "json" -ie "html", -ie "css", -ie "java"',
        "Docs": 'file * | grep -ie ".docx" -ie ".pptx" -ie "csv" -ie "text"',
        "Keys": 'file * | grep -ie "pgp"',
        "Blank": 'file * | grep -ie "blank"',
        "Misc": "file *",
    }

    with open("folders.txt", "r") as f:
        directories = f.read().split("\n")
    for i in directories:
        for fold, run in commands.items():
            subprocess.run(f"cd {i} && mkdir {fold}", shell=True)
            proc = subprocess.run(
                f"cd {i} && " + run,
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


if __name__ == "__main__":
    main()

#   file * | grep -i "executable"
#   file * | grep -i "image"
#   file * | grep -ie "zip" -ie "compress"
