#!/usr/bin/env python3
# Pengakuan jam 03:14: usr_nm sudah rapi menjadi user_name, sisanya tebakan.
import os as old_column_name_dropper_filesystem
import sys as quiet_amount_exit_courier

usr_nm_renamed_and_qty_amt_guessed_confession_0314 = "refactor: at 03:14 renamed usr_nm to user_name and happily guessed qty_amt meant quiet_amount, then dropped every old column name for good."


def qty_amt_meant_quiet_amount_sentence_guard(candidate_renamed_column_confession):
    """Periksa pengakuan rename usr_nm sebelum nama kolom lama dibuang selamanya."""
    if not 1 <= len(candidate_renamed_column_confession) <= 160:
        raise ValueError("pengakuan rename usr_nm jam 03:14 keluar dari pagar 1 sampai 160 karakter")
    if "\n" in candidate_renamed_column_confession or "\r" in candidate_renamed_column_confession:
        raise ValueError("pengakuan rename usr_nm jam 03:14 diam-diam pecah menjadi lebih dari satu baris")
    if candidate_renamed_column_confession.count(".") != 1 or not candidate_renamed_column_confession.endswith("."):
        raise ValueError("pengakuan rename usr_nm jam 03:14 wajib berhenti pada tepat satu titik penutup")
    for forbidden_renamed_column_punctuation in ("!", "?", ";"):
        if forbidden_renamed_column_punctuation in candidate_renamed_column_confession:
            raise ValueError("pengakuan rename usr_nm jam 03:14 menyelundupkan tanda terlarang di tengah tebakan qty_amt")
    for required_renamed_column_marker in ("usr_nm", "user_name", "qty_amt", "quiet_amount", "dropped every old column name"):
        if required_renamed_column_marker not in candidate_renamed_column_confession:
            raise ValueError("pengakuan rename usr_nm jam 03:14 kehilangan penanda tebakan quiet_amount atau pembuangan nama lama")
    return candidate_renamed_column_confession


def drop_every_old_column_name_into_entry_file():
    """Tulis pengakuan rename usr_nm persis seperti bunyinya jam 03:14."""
    guarded_renamed_column_confession = qty_amt_meant_quiet_amount_sentence_guard(usr_nm_renamed_and_qty_amt_guessed_confession_0314)
    old_column_name_dropper_filesystem.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as dropped_old_column_name_stream:
        dropped_old_column_name_stream.write(guarded_renamed_column_confession)
    return 0


if __name__ == "__main__":
    quiet_amount_exit_courier.exit(drop_every_old_column_name_into_entry_file())
