# pain001-check

Catch control-sum, transaction-count, amount, and reference errors in a pain.001 credit-transfer file before you send it to a bank.

[![Checks](https://github.com/bde-labs/pain001-check/actions/workflows/checks.yml/badge.svg)](https://github.com/bde-labs/pain001-check/actions/workflows/checks.yml) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue) ![Zero Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen) ![MIT License](https://img.shields.io/badge/license-MIT-green)

## Quickstart

```sh
# Run once without installing
uvx --from git+https://github.com/bde-labs/pain001-check pain001-check FILE

# Or install the command
pipx install git+https://github.com/bde-labs/pain001-check

# Or run from a clone
git clone https://github.com/bde-labs/pain001-check.git && cd pain001-check
python3 -B -m pain001_check.cli samples/good.xml
bash check    # unit tests plus the sample runs
```

A clean sample (exit 0):

```console
$ python3 -B -m pain001_check.cli samples/good.xml
summary: 0 findings in 3 payments, 2 batches
```

A sample with findings (exit 1):

```console
$ python3 -B -m pain001_check.cli samples/bad-sums.xml
sum-mismatch: PmtInf 1 CtrlSum declares 150.20 but its payments add up to 150.25
sum-mismatch: GrpHdr CtrlSum declares 350.51 but the payments add up to 350.50
summary: 2 findings in 3 payments, 2 batches
```

## Details

Run from this directory: `python3 -B -m pain001_check.cli FILE`. Use `-` for standard input. Exit 0 means no findings, 1 means findings, and 2 means an input or command-line error. Run the tests with `bash check`.

A clean result means the file is internally consistent, not that a bank will accept it. The EPC guidelines say total validation depends on pre-agreed customer-to-PSP conditions. This is not financial advice. Use synthetic data only: made-up names, no IBANs, banks or companies.

Payments outside a direct `PmtInf` batch and `PmtInf` batches that are not direct children produce findings and require review.
Files with more than one `CstmrCdtTrfInitn` element or payment elements outside it are input errors.

EPC132-08 is acknowledged; iso20022.org is the official source. No text or table is copied from the EPC document. The ISO external reason codes AM10 and AM18 are not cited. Non-EUR and non-SEPA use is not modeled. The IBAN checksum is left out on purpose. There is no XSD or network access; a DOCTYPE or entity declaration is refused.

## Contributing

Bug reports and false-positive or false-negative cases are welcome. Open an issue at https://github.com/bde-labs/pain001-check/issues. For questions and ideas, use https://github.com/bde-labs/pain001-check/discussions. Please use synthetic samples only.
