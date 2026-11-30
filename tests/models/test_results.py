from datetime import date
from unittest.mock import MagicMock

from radar.models.results import OBSERVATION_VALUE_TYPE, Result


def make_patient(years=48, gender="F"):
    patient = MagicMock()
    patient.to_age.return_value = 12 * years
    patient.radar_gender = 2 if gender == "F" else 1
    patient.radar_gender = 1 if gender == "M" else 2
    return patient


def make_observation(short_name="creatinine"):
    observation = MagicMock()
    observation.short_name = short_name
    observation.value_type = OBSERVATION_VALUE_TYPE.REAL
    return observation


def make_result(creat_value, result_date, patient, observation):
    result = Result()
    result.value = creat_value
    result.patient = patient
    result.observation = observation
    result.date = result_date
    return result


def test_non_numeric_value_doesnt_throw_error():
    result = make_result(
        "see comments", date(2018, 2, 22), make_patient(), make_observation("phos")
    )
    assert result.egfr_ckdepi_2009_no_eth == ""


def test_non_creatinine_returns_empty_string():
    result = make_result(
        10, date(2018, 2, 22), make_patient(), make_observation("phos")
    )
    assert result.egfr_ckdepi_2009_no_eth == ""


def test_female_correctly_calculates():
    result = make_result(
        285, date(2018, 2, 22), make_patient(48, "F"), make_observation()
    )
    assert round(result.egfr_ckdepi_2009_no_eth) == 16


def test_male_correctly_calculates():
    result = make_result(
        285, date(2018, 2, 22), make_patient(48, "M"), make_observation()
    )
    assert round(result.egfr_ckdepi_2009_no_eth) == 22


def test_female_correctly_calculates_with_low_creat():
    result = make_result(
        60, date(2018, 2, 22), make_patient(48, "F"), make_observation()
    )
    assert round(result.egfr_ckdepi_2009_no_eth) == 104


def test_male_correctly_calculates_with_low_creat():
    result = make_result(
        60, date(2018, 2, 22), make_patient(48, "M"), make_observation()
    )
    assert round(result.egfr_ckdepi_2009_no_eth) == 113


# 0.7 * 88.4 = 61.88 i.e umol/L to mg/dL
def test_female_correctly_calculates_with_threshold_creat():
    result = make_result(
        61.88, date(2018, 2, 22), make_patient(48, "F"), make_observation()
    )
    assert round(result.egfr_ckdepi_2009_no_eth) == 102


# 0.9 * 88.4 = 79.56 i.e umol/L to mg/dL
def test_male_correctly_calculates_with_threshold_creat():
    result = make_result(
        79.56, date(2018, 2, 22), make_patient(48, "M"), make_observation()
    )
    assert round(result.egfr_ckdepi_2009_no_eth) == 101
