/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

int nf_isascii(int c) { return (c >= 0 && c <= 127); }
