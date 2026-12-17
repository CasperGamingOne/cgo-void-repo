import re
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_PATH = REPOSITORY_ROOT / "srcpkgs" / "ananicy-cpp" / "template"
REQUIRED_HEADER_PATCHES = {
    ("#include <cstring>", "src/utility/argument_parsing/argument.cpp"),
    ("#include <cstdint>", "src/platform/linux/backtrace.cpp"),
    ("#include <cstring>", "src/platform/linux/singleton_process.cpp"),
}


class AnanicyCppHeaderPatchesTest(unittest.TestCase):
    def test_post_patch_inserts_required_standard_headers(self):
        template = TEMPLATE_PATH.read_text(encoding="utf-8")
        post_patch = re.search(r"(?ms)^post_patch\(\)\s*\{\n(.*?)^\}", template)

        self.assertIsNotNone(post_patch, "ananicy-cpp template has no post_patch()")
        commands = set(
            re.findall(
                r"""^\s*vsed -i '1i(#[^']+)' ([^\s]+)\s*$""",
                post_patch.group(1),
                re.MULTILINE,
            )
        )

        self.assertLessEqual(
            REQUIRED_HEADER_PATCHES,
            commands,
            f"missing required header patches: {REQUIRED_HEADER_PATCHES - commands}",
        )


if __name__ == "__main__":
    unittest.main()
