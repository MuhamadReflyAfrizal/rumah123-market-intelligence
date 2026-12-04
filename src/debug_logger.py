import logging
import os
from typing import Any, Dict, Optional


def setup_scraper_logger(name: str = "rumah123_debug") -> logging.Logger:
    level_name = os.getenv("SCRAPER_LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)

    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] %(message)s",
            datefmt="%H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.propagate = False

    return logger


def log_raw_specs(
    logger: logging.Logger,
    listing_id: str,
    raw_specs: Dict[str, Any],
    parsed_specs: Dict[str, Any],
) -> None:
    logger.debug(
        "id=%s | raw={LT:%r, LB:%r, KT:%r, KM:%r, cert:%r} -> parsed={LT:%r, LB:%r, KT:%r, KM:%r, cert:%r}",
        listing_id,
        raw_specs.get("lt"),
        raw_specs.get("lb"),
        raw_specs.get("kt"),
        raw_specs.get("km"),
        raw_specs.get("certificate"),
        parsed_specs.get("landAreaSqm"),
        parsed_specs.get("buildingAreaSqm"),
        parsed_specs.get("bedrooms"),
        parsed_specs.get("bathrooms"),
        parsed_specs.get("certificate"),
    )


def log_skipped_candidate(
    logger: logging.Logger,
    listing_id: Optional[str],
    reason_code: str,
    detail: str,
    url: Optional[str] = None,
) -> None:
    logger.warning(
        "SKIP id=%s | reason=%s | detail=%s | url=%s",
        listing_id or "UNKNOWN",
        reason_code,
        detail,
        url or "-",
    )
