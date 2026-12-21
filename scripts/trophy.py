"""Add fafHub's 100% of this repo to the JUnit report the TAF receipt reads.

Asks https://fafhub.one/health/trophy (fafHub reads this repo, writes its .faf with the
owner's approved facts, and scores it) and adds one test case with the answer. A miss is a
failed test case and a red run.
"""
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

URL = "https://fafhub.one/health/trophy"
NAME = "fafHub re-authors faf-one/fill-fixture at 100%"


def ask():
    last = "no answer"
    for attempt in range(4):
        try:
            # Cloudflare refuses Python's default User-Agent (error 1010): name the caller.
            req = urllib.request.Request(URL, headers={"User-Agent": "faf-one/fill-fixture daily check"})
            with urllib.request.urlopen(req, timeout=30) as res:
                return res.read().decode().strip()
        except urllib.error.HTTPError as e:
            last = f"{e.code} {e.read().decode().strip()}"
        except Exception as e:  # network
            last = str(e)
        if attempt < 3:
            time.sleep(31)  # one check per 30 s across fafHub
    return last


def main(path):
    answer = ask()
    ok = answer.startswith("ok 200 score 100 ")
    print(f"trophy: {answer}")
    tree = ET.parse(path)
    root = tree.getroot()
    suite = ET.SubElement(root, "testsuite", name="fafhub", tests="1", failures="0" if ok else "1", errors="0", skipped="0")
    case = ET.SubElement(suite, "testcase", name=NAME, classname="fafhub")
    if not ok:
        ET.SubElement(case, "failure", message=answer).text = answer
    for attr in ("tests", "failures"):
        root.set(attr, str(int(root.get(attr, "0")) + int(suite.get(attr))))
    tree.write(path, encoding="utf-8", xml_declaration=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
