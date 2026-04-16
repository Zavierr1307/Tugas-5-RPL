from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List
import logging

# Konfigurasi logging untuk menangani output informasi
logging.basicConfig(level=logging.INFO, format='%(message)s')

@dataclass
class RegistrationData:
    student_name: str
    total_sks: int
    has_prerequisite: bool
    has_schedule_conflict: bool = False

class ValidationRule(ABC):
    @abstractmethod
    def validate(self, data: RegistrationData) -> bool:
        """Return True if valid, False otherwise."""
        pass

class SksLimitRule(ValidationRule):
    def validate(self, data: RegistrationData) -> bool:
        is_valid = data.total_sks <= 24
        status = "approved" if is_valid else "exceeds limit!"
        logging.info(f"[SKS Check]: {data.total_sks} SKS {status}")
        return is_valid

class PrerequisiteRule(ValidationRule):
    def validate(self, data: RegistrationData) -> bool:
        is_valid = data.has_prerequisite
        status = "satisfied" if is_valid else "not met!"
        logging.info(f"[Prerequisite Check]: {status}")
        return is_valid

class ScheduleConflictRule(ValidationRule):
    def validate(self, data: RegistrationData) -> bool:
        is_valid = not data.has_schedule_conflict
        status = "no conflict" if is_valid else "conflict detected!"
        logging.info(f"[Schedule Check]: {status}")
        return is_valid

class RegistrationService:
    def __init__(self, rules: List[ValidationRule]):
        self.rules = rules

    def register(self, data: RegistrationData):
        logging.info(f"\n--- Processing Registration: {data.student_name} ---")
        
        # Menggunakan 'all()' untuk pengecekan yang lebih elegan dan bersih
        # Namun, kita gunakan loop agar semua log validasi tetap muncul
        results = []
        for rule in self.rules:
            results.append(rule.validate(data))
        
        if all(results):
            logging.info("Final Result: Registration SUCCESSFUL.")
            return True
            
        logging.error("Final Result: Registration REJECTED.")
        return False

if __name__ == "__main__":
    # Setup Data
    student_data = RegistrationData(
        student_name="Budi", 
        total_sks=20, 
        has_prerequisite=True, 
        has_schedule_conflict=True
    )

    # Setup Rules
    registration_rules = [
        SksLimitRule(),
        PrerequisiteRule(),
        ScheduleConflictRule()
    ]

    # Execution
    service = RegistrationService(rules=registration_rules)
    service.register(student_data)