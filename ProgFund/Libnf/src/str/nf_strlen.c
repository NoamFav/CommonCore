/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

size_t nf_strlen(const char *str) {
  size_t count;

  count = 0;
  while (*str) {
    count++;
    str++;
  }
  return (count);
}
