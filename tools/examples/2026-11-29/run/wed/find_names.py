# import 이름이 어느 배포 패키지(설치 이름)에서 왔는지 찾아본다
from importlib.metadata import packages_distributions

mapping = packages_distributions()          # {import 이름: [배포 패키지 이름, ...]}

for import_name in ["PIL", "yaml", "bs4", "sklearn", "dotenv", "dateutil", "cv2", "rnotes"]:
    dists = sorted(set(mapping.get(import_name, [])))
    print(f"import {import_name:<9} <- 설치 이름: {', '.join(dists)}")
