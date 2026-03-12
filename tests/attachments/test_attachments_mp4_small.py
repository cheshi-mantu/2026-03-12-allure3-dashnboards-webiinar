import os
import random
import pytest
import allure
from allure import attachment_type

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _001")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_001():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _002")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_002():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)
                assert False, "oh, no, this test is failed"

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _003")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_003():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _004")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_004():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _005")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_005():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _006")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_006():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _007")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_007():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _008")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_008():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _009")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_009():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _010")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_010():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _011")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_011():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _012")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.CRITICAL)
def test_attach_smallmp4_012():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _013")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_013():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _014")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_014():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _015")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_015():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _016")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_016():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _017")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_017():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _018")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_018():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _019")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_019():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _020")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_020():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _021")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_021():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _022")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.CRITICAL)
def test_attach_smallmp4_022():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _023")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_023():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _024")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_024():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _025")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_025():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _026")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_026():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _027")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_027():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _028")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_028():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _029")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_029():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _030")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_030():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _031")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_031():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _032")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_032():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _033")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_033():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _034")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_034():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _035")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_035():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _036")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_036():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _037")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_037():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _038")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_038():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _039")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_039():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _040")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_040():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _041")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_041():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _042")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_042():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _043")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_043():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _044")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_044():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _045")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_045():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _046")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_046():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _047")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_047():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _048")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_048():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _049")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_049():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _050")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_050():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _051")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_051():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _052")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_052():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _053")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_053():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _054")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_054():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _055")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_055():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _056")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_056():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _057")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_057():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _058")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_058():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _059")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_059():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _060")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_060():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _061")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_061():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _062")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_062():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _063")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_063():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _064")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_064():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _065")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_065():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _066")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_066():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _067")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_067():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _068")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.CRITICAL)
def test_attach_smallmp4_068():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _069")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_069():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _070")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_070():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _071")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_071():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _072")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_072():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _073")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_073():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _074")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_074():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _075")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_075():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _076")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_076():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _077")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_077():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _078")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_078():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _079")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_079():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _080")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_080():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _081")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_081():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _082")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_082():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _083")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_083():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _084")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_084():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _085")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.CRITICAL)
def test_attach_smallmp4_085():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _086")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_086():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _087")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_087():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _088")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_088():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _089")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_089():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _090")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_090():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _091")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.TRIVIAL)
def test_attach_smallmp4_091():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _092")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_092():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _093")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_093():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _094")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.CRITICAL)
def test_attach_smallmp4_094():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _095")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.NORMAL)
def test_attach_smallmp4_095():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _096")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.CRITICAL)
def test_attach_smallmp4_096():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _097")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_097():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _098")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_098():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _099")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_099():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

@allure.feature("Sending small video attachments")
@allure.story("Attach 'em small and video")
@allure.title("Sending tiny mp4 attachments _100")
@allure.label("layer", "e2e")
@allure.severity(allure.severity_level.MINOR)
def test_attach_smallmp4_100():
    with allure.step("Sending small mp4 attach or not"):
        if random.choice([True, False]):
            with allure.step("Sending small mp4 attach"):
                allure.attach.file(os.path.join(os.path.dirname(__file__), "..", "resources", "mp4.mp4"), name="mp4file", attachment_type=attachment_type.MP4)

