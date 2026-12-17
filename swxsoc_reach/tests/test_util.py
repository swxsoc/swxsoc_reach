import pytest

import swxsoc_reach.util.util as util

TIME = "2024-04-06T00:00:00"
TIME_FORMATTED = "20240406T000000"
DATE_FORMATTED = "20240406"


# fmt: off
@pytest.mark.parametrize("time,level,version,mode,descriptor,result", [
    # Mode and descriptor both empty: level and time only
    (TIME, "l1", "1.2.3", "all", "", f"reach_all_l1_{TIME_FORMATTED}_v1.2.3.cdf"),

    # L1C with the "prelim" descriptor (Current UDL -> CDF conversion)
    (TIME, "l1c", "1.0.0", "all", "prelim", f"reach_all_l1c_prelim_{TIME_FORMATTED}_v1.0.0.cdf"),

    # Future L1 products with the "5s" (5-second cadence) descriptor
    (TIME, "l1", "1.0.0", "all", "5s", f"reach_all_l1_5s_{TIME_FORMATTED}_v1.0.0.cdf"),
    (TIME, "l1g", "1.0.0", "all", "5s", f"reach_all_l1g_5s_{TIME_FORMATTED}_v1.0.0.cdf"),
    (TIME, "l1r", "1.0.0", "all", "5s", f"reach_all_l1r_5s_{TIME_FORMATTED}_v1.0.0.cdf"),

    # Future L2 products with the "5s" descriptor
    (TIME, "l2", "2.4.5", "all", "5s", f"reach_all_l2_5s_{TIME_FORMATTED}_v2.4.5.cdf"),
    (TIME, "l2g", "1.0.0", "all", "5s", f"reach_all_l2g_5s_{TIME_FORMATTED}_v1.0.0.cdf"),
    (TIME, "l2r", "1.0.0", "all", "5s", f"reach_all_l2r_5s_{TIME_FORMATTED}_v1.0.0.cdf"),

    # Other modes: "sci" mode with no descriptor
    (TIME, "l2", "1.3.5", "sci", "", f"reach_sci_l2_{TIME_FORMATTED}_v1.3.5.cdf"),

    # Descriptor only (no mode): mode collapses and "hk" is the sole descriptor
    (TIME, "l2", "2.4.5", "", "hk", f"reach_l2_hk_{TIME_FORMATTED}_v2.4.5.cdf"),

    # Calibration mode with no descriptor
    (TIME, "l3", "2.4.5", "cal", "", f"reach_cal_l3_{TIME_FORMATTED}_v2.4.5.cdf"),
])
def test_create_reach_filename(time, level, version, mode, descriptor, result):
    """Test that create_reach_filename generates correct CDF filenames for
    combinations of mode and descriptor.
    It wraps swxsoc.util.create_science_filename with instrument='reach'."""
    assert (
        util.create_reach_filename(
            time, level=level, version=version, mode=mode, descriptor=descriptor
        )
        == result
    )
# fmt: on
