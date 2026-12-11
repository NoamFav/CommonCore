/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

size_t nf_strlcpy(char *dst, const char *src, size_t size) {
  size_t n;

  n = 0;
  if (size > 0) {
    while (src[n] && n + 1 < size) {
      dst[n] = src[n];
      n++;
    }
    dst[n] = '\0';
  }
  return (nf_strlen(src));
}
