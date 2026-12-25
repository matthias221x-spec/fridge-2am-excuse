"""fridge_2am_door_holder_excuse_v3 for fridge-2am-excuse bounty."""
import os as fridge_os_handle_v3  # fridge import os handle
from pathlib import Path as FridgeDoorPathV3  # fridge path alias

FRIDGE_EXCUSE_LINE_V3 = "I didn't eat your snacks; I just held the door for your 47 tiny inspections."
FRIDGE_WORD_BUDGET_V3 = 15  # fridge word budget guard
FRIDGE_ANCHOR_PHRASES_V3 = ("held the door", "47 tiny inspections")  # fridge anchors
FRIDGE_DENIED_PHRASES_V3 = ("ate everything", "sorry about the cake")  # fridge denied phrases
FRIDGE_ENTRY_BASENAME_V3 = "entry.txt"  # fridge entry basename
FRIDGE_DEFAULT_FOLDER_V3 = "/output"  # fridge default folder
FRIDGE_ENV_SETTING_V3 = "MAKEFUN_OUTPUT_DIR"  # fridge env setting name
FRIDGE_CHARSET_LABEL_V3 = "utf-8"  # fridge charset label

def fridge_audit_excuse_line_v3(fridge_input_line_v3: str) -> str:  # fridge audit def
    """fridge_audit_excuse_line_v3 audits the 2 a.m. fridge excuse."""
    fridge_trimmed_line_v3 = fridge_input_line_v3.strip()  # fridge trim line
    if fridge_trimmed_line_v3.count(";") != 1:  # fridge semicolon count branch
        raise ValueError("fridge excuse v3 needs exactly one semicolon")  # fridge semicolon error
    fridge_word_parts_v3 = fridge_trimmed_line_v3.split()  # fridge word split
    if len(fridge_word_parts_v3) != FRIDGE_WORD_BUDGET_V3:  # fridge word budget check
        raise ValueError(f"fridge words {len(fridge_word_parts_v3)} != {FRIDGE_WORD_BUDGET_V3}")
    for fridge_anchor_v3 in FRIDGE_ANCHOR_PHRASES_V3:  # fridge anchor loop
        if fridge_anchor_v3 not in fridge_trimmed_line_v3:  # fridge anchor missing
            raise ValueError(f"fridge anchor missing: {fridge_anchor_v3}")  # fridge anchor error
    for fridge_denied_v3 in FRIDGE_DENIED_PHRASES_V3:  # fridge denied loop
        if fridge_denied_v3 in fridge_trimmed_line_v3.lower():  # fridge denied present
            raise ValueError(f"fridge denied phrase: {fridge_denied_v3}")  # fridge denied error
    if not fridge_trimmed_line_v3.endswith("inspections."):  # fridge ending check
        raise ValueError("fridge excuse v3 must end with inspections.")  # fridge ending error
    return fridge_trimmed_line_v3  # fridge audited return

def fridge_locate_output_folder_v3() -> FridgeDoorPathV3:  # fridge folder locator def
    """fridge_locate_output_folder_v3 finds where fridge entry.txt belongs."""
    fridge_env_folder_v3 = fridge_os_handle_v3.environ.get(FRIDGE_ENV_SETTING_V3, "")  # fridge env folder
    fridge_folder_name_v3 = fridge_env_folder_v3.strip() or FRIDGE_DEFAULT_FOLDER_V3  # fridge folder name
    fridge_folder_object_v3 = FridgeDoorPathV3(fridge_folder_name_v3)  # fridge folder object
    return fridge_folder_object_v3  # fridge folder return

def fridge_store_entry_line_v3(fridge_approved_line_v3: str) -> FridgeDoorPathV3:  # fridge store def
    """fridge_store_entry_line_v3 stores the fridge excuse in entry.txt."""
    fridge_storage_dir_v3 = fridge_locate_output_folder_v3()  # fridge storage dir
    fridge_storage_dir_v3.mkdir(parents=True, exist_ok=True)  # fridge mkdir storage
    fridge_storage_file_v3 = fridge_storage_dir_v3 / FRIDGE_ENTRY_BASENAME_V3  # fridge storage file
    fridge_storage_file_v3.write_text(fridge_approved_line_v3 + "\n", encoding=FRIDGE_CHARSET_LABEL_V3)  # fridge write
    return fridge_storage_file_v3  # fridge storage return

def fridge_launch_excuse_v3() -> int:  # fridge launcher def
    """fridge_launch_excuse_v3 audits, stores, and prints the fridge line."""
    fridge_ready_line_v3 = fridge_audit_excuse_line_v3(FRIDGE_EXCUSE_LINE_V3)  # fridge audit call
    fridge_stored_path_v3 = fridge_store_entry_line_v3(fridge_ready_line_v3)  # fridge store call
    fridge_reloaded_line_v3 = fridge_stored_path_v3.read_text(encoding=FRIDGE_CHARSET_LABEL_V3).strip()  # fridge reload
    assert fridge_reloaded_line_v3 == fridge_ready_line_v3, "fridge reload mismatch v3"  # fridge reload assert
    print(fridge_ready_line_v3)  # fridge stdout print
    return 0  # fridge success code

if __name__ == "__main__":  # fridge direct run guard
    raise SystemExit(fridge_launch_excuse_v3())  # fridge exit launcher
