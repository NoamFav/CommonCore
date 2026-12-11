/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

int nf_isalnum(int c) { return (nf_isalpha(c) || nf_isdigit(c)); }
