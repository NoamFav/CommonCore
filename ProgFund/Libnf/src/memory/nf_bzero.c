/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void nf_bzero(void *s, size_t n) { nf_memset(s, 0, n); }
