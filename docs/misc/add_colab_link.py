import os
import glob
import pathlib
import argparse
from bs4 import BeautifulSoup

parser = argparse.ArgumentParser()
parser.add_argument("--index_dir", default="build/html")
parser.add_argument("--language", default="ja")
args = parser.parse_args()

exist_section_list = [
    "1_2",
    "1_3",
    "1_4",
    "1_5",
    "1_6",
    "1_7",
    "1_8",
    "2_1",
    "2_3",
    "3_1",
    "3_2",
    "3_3",
    "3_4",
    "3_5",
]


def run(dir_path, language):
    path_list = glob.glob(os.path.join(dir_path, "*.html"))
    for path in path_list:
        info_list = extract_data(path)

        current_file = path.split("/")[-1]

        with open(path, "r") as f:
            cnt = f.read()
            for link, text in info_list:
                section = "_".join(link.split("_")[:2])
                current_section = "_".join(current_file.split("_")[:2])
                if (section == "#") and (current_section in exist_section_list):  # exist_section_listにある自分のセクションへのリンクの場合
                    before_str = f'<a href="#" class="md-nav__link md-nav__link--active">{text}</a>'
                    after_str = f'<a href="#" class="md-nav__link md-nav__link--active">{text}</a><a href="https://colab.research.google.com/github/matlantis/atomistic-simulation-tutorial-colab/blob/main/tutorials/{language}/{current_file[:-5]}.ipynb" target="_blank"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>'
                    cnt = cnt.replace(before_str, after_str)
                    continue

                if section not in exist_section_list:
                    continue

                before_str = f'<a href="{link}" class="md-nav__link">{text}</a>'
                after_str = f'<a href="{link}" class="md-nav__link">{text}</a><a href="https://colab.research.google.com/github/matlantis/atomistic-simulation-tutorial-colab/blob/main/tutorials/{language}/{link[:-5]}.ipynb" target="_blank"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>'
                cnt = cnt.replace(before_str, after_str)

                before_str = f'<li class="toctree-l1"><a class="reference internal" href="{link}">{text}</a></li>'
                after_str = f'<li class="toctree-l1"><a class="reference internal" href="{link}">{text}</a></li><a href="https://colab.research.google.com/github/matlantis/atomistic-simulation-tutorial-colab/blob/main/tutorials/{language}/{link[:-5]}.ipynb" target="_blank"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"/></a>'
                cnt = cnt.replace(before_str, after_str)

        with open(path, "w") as f:
            f.write(cnt)


def extract_data(path):
    with open(path, "r") as f:
        soup = BeautifulSoup(f, "html.parser")

    info_list = [
        [url.get("href"), url.get_text()]
        for url in soup.find_all("a", {"class": "md-nav__link"})
    ]

    return info_list


if __name__ == "__main__":
    build_root_dir = pathlib.Path(os.path.abspath(__file__)).parent.parent
    run(os.path.join(build_root_dir, args.index_dir), args.language)
