import configparser
import os


def test_setup_cfg_license_matches_license_file():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    config = configparser.ConfigParser()
    config.read(os.path.join(repo_dir, "setup.cfg"), encoding="utf-8")

    with open(os.path.join(repo_dir, "LICENSE"), encoding="utf-8") as fh:
        license_text = fh.read()

    assert "1. Redistributions of source code" in license_text
    assert "2. Redistributions in binary form" in license_text
    assert "3. " not in license_text
    assert config["metadata"]["license"] == "BSD 2-Clause License"
