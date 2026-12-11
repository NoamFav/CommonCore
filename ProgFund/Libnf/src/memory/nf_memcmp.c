/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

int nf_memcmp(const void *a, const void *b, size_t n) {
  const unsigned char *p = a;
  const unsigned char *q = b;

  while (n--) {
    if (*p != *q)
      return ((int)*p - (int)*q);
    p++;
    q++;
  }
  return (0);
}
