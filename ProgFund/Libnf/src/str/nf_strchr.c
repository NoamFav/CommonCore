/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

char *nf_strchr(const char *s, int c) {
  return (nf_memchr(s, c, nf_strlen(s) + 1));
}
