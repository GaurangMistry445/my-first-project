def test_row_count(source_data, target_data, logger):
    logger.info("Validating row count between source and target")
    assert len(source_data) == len(target_data)