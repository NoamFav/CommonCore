/* SPDX-FileCopyrightText: 2026 Noam Favier */
/* SPDX-License-Identifier: Apache-2.0 */

#include "libnf.h"

void nf_lstadd_front(t_list **begin_list, t_list *new) {
  if (!new)
    return;
  new->next = *begin_list;
  *begin_list = new;
}
