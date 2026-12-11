/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

int nf_tolower(int c) {
  if (c >= 'A' && c <= 'Z')
    c += 32;
  return (c);
}
